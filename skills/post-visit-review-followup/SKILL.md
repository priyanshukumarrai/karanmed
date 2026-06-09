---
name: post-visit-review-followup
description: Post-visit patient follow-up logic for collecting Google reviews and referrals from patients after their appointment.
---

# Post-Visit Review Follow-up Logic

This skill covers the process of following up with patients after their visit at Karan Medical Clinic to collect Google reviews and referrals.

## Workflow
1. **Find visited patients:** Query appointments where `appointment_time` has passed and status is `scheduled` (patient has visited)
2. **Check duplicates:** Ensure no follow-up has already been sent (dedup via `reviews` table)
3. **Generate message:** Create warm, short, never-pushy message with Google review link and referral info
4. **Log the follow-up:** Store in `reviews` table for tracking and KPI measurement
5. **Track outcomes:** Mark when patient submits a review or gives a referral

## Follow-up Message Template
```
Hi [Name], glad you visited Karan Medical today! If we helped you,
a quick Google review means the world to us 🙏 [link].
Also — if a friend or family member ever needs a doctor, we're open 24/7.
Feel free to share our number: 078709 98505. Take care!
```

## Database Schema
The `reviews` table tracks all follow-ups:
```sql
CREATE TABLE reviews (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  appointment_id INTEGER,
  lead_id INTEGER,
  followup_sent_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  review_submitted INTEGER DEFAULT 0,
  review_platform TEXT DEFAULT 'google',
  referral_given INTEGER DEFAULT 0,
  notes TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## CLI Usage
```bash
# Dry run: show pending follow-ups without logging
python3 review_followup.py

# Process and log follow-ups
python3 review_followup.py --send

# Show all follow-up records with KPIs
python3 review_followup.py --status

# Mark a review as submitted (by appointment_id)
python3 review_followup.py --mark-reviewed <appointment_id>

# Mark a referral as given (by appointment_id)
python3 review_followup.py --mark-referral <appointment_id>
```

## Reference Implementation
See `review_followup.py` in the agent's home directory (`/home/agent-review-agent/`) or the shared copy at `/home/team/shared/review_followup.py`.