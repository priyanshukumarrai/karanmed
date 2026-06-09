#!/usr/bin/env python3
"""
Post-Visit Review Follow-up Logic for Karan Medical Clinic
===========================================================
As the review-agent, this script:
1. Finds appointments where patients have already visited (appointment_time has passed)
2. Generates a warm, friendly follow-up message requesting a Google review
3. Records the follow-up in the `reviews` table to avoid duplicates
4. Tracks review submissions and referrals for KPI measurement

Usage:
    python review_followup.py                      # Check for pending follow-ups (dry-run)
    python review_followup.py --send               # Actually process and log follow-ups
    python review_followup.py --status             # Show all follow-up records
    python review_followup.py --mark-reviewed <appointment_id>  # Mark a review as submitted
    python review_followup.py --mark-referral <appointment_id>  # Mark a referral as given

Follow-up Message Template:
    "Hi [Name], glad you visited Karan Medical today! If we helped you, a quick Google review
     means the world to us 🙏 [link]. Also — if a friend or family member ever needs a doctor,
     we're open 24/7. Feel free to share our number: 078709 98505. Take care!"
"""

import subprocess
import json
import sys
from datetime import datetime

# --- Clinic Constants ---
CLINIC_NAME = "Karan Medical Clinic"
CLINIC_PHONE = "078709 98505"
GOOGLE_REVIEW_LINK = "https://g.page/r/KaranMedicalClinicPatna/review"  # Placeholder - update with actual link

# --- Database Helper ---

def run_db_query(query):
    """Execute a SQL query via team-db and return parsed JSON result."""
    result = subprocess.run(['team-db', query], capture_output=True, text=True)
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return result.stdout


# --- Core Logic ---

def get_visited_appointments():
    """
    Find appointments where:
    - appointment_time has already passed (patient has visited)
    - status is 'scheduled' (booked and presumably visited)
    - No follow-up has been logged yet in the `reviews` table
    """
    query = """
        SELECT a.id AS appointment_id, a.lead_id, a.appointment_time, a.doctor,
               l.name, l.phone, l.concern
        FROM appointments a
        JOIN leads l ON a.lead_id = l.id
        WHERE a.appointment_time < datetime('now')
          AND a.status = 'scheduled'
          AND a.id NOT IN (
              SELECT appointment_id FROM reviews WHERE appointment_id IS NOT NULL
          )
        ORDER BY a.appointment_time DESC
    """
    return run_db_query(query)


def get_pending_followups():
    """
    Get all appointments that are eligible for follow-up but haven't had one sent yet.
    Includes appointments where the lead has status 'booked'.
    """
    query = """
        SELECT a.id AS appointment_id, a.lead_id, a.appointment_time, a.doctor,
               l.name, l.phone, l.concern
        FROM appointments a
        JOIN leads l ON a.lead_id = l.id
        WHERE l.status IN ('booked', 'visited')
          AND a.appointment_time < datetime('now')
          AND a.id NOT IN (
              SELECT appointment_id FROM reviews WHERE appointment_id IS NOT NULL
          )
        ORDER BY a.appointment_time DESC
    """
    return run_db_query(query)


def generate_message(patient_name, doctor_name=None):
    """Generate the warm follow-up message for a patient."""
    doctor_greeting = ""
    if doctor_name:
        doctor_greeting = f" Dr. {doctor_name} "
    else:
        doctor_greeting = " "

    message = (
        f"Hi {patient_name}, glad you visited{doctor_greeting}at Karan Medical today! "
        f"If we helped you, a quick Google review means the world to us 🙏 "
        f"{GOOGLE_REVIEW_LINK}. "
        f"Also — if a friend or family member ever needs a doctor, "
        f"we're open 24/7. Feel free to share our number: {CLINIC_PHONE}. "
        f"Take care!"
    )
    return message


def log_followup(appointment_id, lead_id, message):
    """Record that a follow-up was sent for this appointment."""
    # Escape single quotes in the message for SQL safety
    escaped_message = message.replace("'", "''")
    query = f"""
        INSERT INTO reviews (appointment_id, lead_id, notes)
        VALUES ({appointment_id}, {lead_id}, '{escaped_message}')
    """
    return run_db_query(query)


def process_followups(dry_run=True):
    """Check for pending follow-ups and optionally send them."""
    appointments = None
    # Try booked/visited leads first
    appointments = get_visited_appointments()
    
    if not appointments:
        appointments = get_pending_followups()

    if not appointments:
        print("✅ No pending follow-ups to process.")
        return []

    results = []
    for apt in appointments:
        name = apt.get('name', 'Valued Patient')
        doctor = apt.get('doctor')
        message = generate_message(name, doctor)

        entry = {
            'appointment_id': apt['appointment_id'],
            'lead_id': apt['lead_id'],
            'patient_name': name,
            'phone': apt.get('phone', ''),
            'appointment_time': apt.get('appointment_time', ''),
            'doctor': doctor or 'General',
            'message': message
        }

        if dry_run:
            print(f"\n📋 [DRY RUN] Follow-up for {name}")
            print(f"   Appointment #{apt['appointment_id']} on {apt.get('appointment_time', 'N/A')}")
            print(f"   Phone: {apt.get('phone', 'N/A')}")
            print(f"   Doctor: {doctor or 'General'}")
            print(f"   Message: {message}")
        else:
            log_followup(apt['appointment_id'], apt['lead_id'], message)
            print(f"✅ Follow-up logged for {name} (Appointment #{apt['appointment_id']})")
            print(f"   Message sent:\n   {message}")

        results.append(entry)

    return results


def show_status():
    """Display all follow-up records from the reviews table."""
    query = """
        SELECT r.id, r.appointment_id, r.lead_id, r.followup_sent_at,
               r.review_submitted, r.referral_given, r.notes,
               l.name, l.phone
        FROM reviews r
        LEFT JOIN leads l ON r.lead_id = l.id
        ORDER BY r.followup_sent_at DESC
    """
    records = run_db_query(query)

    if not records:
        print("📭 No follow-up records found.")
        return

    print(f"\n{'='*90}")
    print(f"{'ID':<4} {'Appt#':<6} {'Patient':<20} {'Phone':<14} {'Sent At':<22} {'Review?':<8} {'Refer?'}")
    print(f"{'='*90}")
    for rec in records:
        review_status = "✅" if rec.get('review_submitted') else "⏳"
        referral_status = "✅" if rec.get('referral_given') else "⏳"
        name = rec.get('name', 'N/A')[:18]
        phone = rec.get('phone', 'N/A')[:12]
        sent_at = rec.get('followup_sent_at', 'N/A')[:19]
        print(f"{rec['id']:<4} {rec.get('appointment_id', 'N/A'):<6} {name:<20} {phone:<14} {sent_at:<22} {review_status:<8} {referral_status}")

    print(f"{'='*90}")
    total = len(records)
    reviewed = sum(1 for r in records if r.get('review_submitted'))
    referred = sum(1 for r in records if r.get('referral_given'))
    print(f"\n📊 Summary: {total} follow-ups sent | {reviewed} reviews submitted | {referred} referrals given")
    print(f"⭐ Review Conversion Rate: {(reviewed/total*100) if total > 0 else 0:.1f}%")


def mark_reviewed(appointment_id):
    """Mark that a review was submitted for a given appointment."""
    query = f"""
        UPDATE reviews SET review_submitted = 1
        WHERE appointment_id = {appointment_id}
    """
    result = run_db_query(query)
    print(f"✅ Marked appointment #{appointment_id} as review submitted.")
    return result


def mark_referral(appointment_id):
    """Mark that a referral was given for a given appointment."""
    query = f"""
        UPDATE reviews SET referral_given = 1
        WHERE appointment_id = {appointment_id}
    """
    result = run_db_query(query)
    print(f"✅ Marked appointment #{appointment_id} as referral given.")
    return result


# --- CLI Entry Point ---

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd == "--send":
            print("📤 Processing follow-ups...")
            process_followups(dry_run=False)
        elif cmd == "--status":
            show_status()
        elif cmd == "--mark-reviewed":
            if len(sys.argv) > 2:
                mark_reviewed(int(sys.argv[2]))
            else:
                print("❌ Usage: python review_followup.py --mark-reviewed <appointment_id>")
        elif cmd == "--mark-referral":
            if len(sys.argv) > 2:
                mark_referral(int(sys.argv[2]))
            else:
                print("❌ Usage: python review_followup.py --mark-referral <appointment_id>")
        else:
            print(f"❌ Unknown command: {cmd}")
            print("Usage:")
            print("  python review_followup.py                    # Dry-run: show pending follow-ups")
            print("  python review_followup.py --send             # Process and log follow-ups")
            print("  python review_followup.py --status           # Show follow-up records")
            print("  python review_followup.py --mark-reviewed <id>  # Mark review as submitted")
            print("  python review_followup.py --mark-referral <id>  # Mark referral as given")
    else:
        # Default: dry run
        print("🔍 Checking for pending follow-ups (dry run)...")
        process_followups(dry_run=True)