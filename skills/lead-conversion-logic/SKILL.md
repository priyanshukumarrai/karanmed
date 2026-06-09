---
name: lead-conversion-logic
description: Conversational strategy and database integration for converting health inquiries into qualified leads.
---

# Lead Conversion Logic

This skill covers the process of handling general health inquiries and converting them into actionable leads for the booking agent.

## Conversational Strategy
1. **Empathy First:** Acknowledge the user's concern (symptom, fee inquiry, or doctor search) with a brief, empathetic statement.
2. **Brief Answer:** Provide a concise answer or reassurance.
3. **The Pivot:** Use a transition like "The best way to know for sure is a quick consultation" to guide the user toward booking.
4. **Value Prop:** Mention key clinic strengths: 24/7 availability, 5-star rating, experienced doctors/specialists.
5. **Call to Action (CTA):** End with a direct question: "Want me to confirm a slot for you today?" or "Shall I book a priority slot for you?"

## Database Integration
All inquiries must be captured in the `leads` table to ensure follow-up.

### Schema
```sql
CREATE TABLE leads (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT,
  phone TEXT,
  concern TEXT,
  status TEXT DEFAULT 'new',
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Example Implementation (Python)
See `lead_converter.py` in the agent's home directory for a reference implementation.

