import subprocess
import json
import sys

def run_db_query(query):
    try:
        result = subprocess.check_output(['team-db', query], stderr=subprocess.STDOUT)
        return json.loads(result)
    except subprocess.CalledProcessError as e:
        print(f"Error executing query: {e.output.decode()}")
        return None
    except json.JSONDecodeError:
        return []

def book_appointment(lead_id, appointment_time, doctor):
    # 1. Verify lead exists
    lead_query = f"SELECT id FROM leads WHERE id = {lead_id}"
    lead = run_db_query(lead_query)
    
    if not lead:
        return {"success": False, "message": f"Lead with ID {lead_id} not found."}

    # 2. Insert appointment
    appt_query = f"INSERT INTO appointments (lead_id, appointment_time, doctor) VALUES ({lead_id}, '{appointment_time}', '{doctor}')"
    run_db_query(appt_query)

    # 3. Update lead status
    update_query = f"UPDATE leads SET status = 'booked' WHERE id = {lead_id}"
    run_db_query(update_query)

    return {"success": True, "message": f"Appointment booked for lead {lead_id} at {appointment_time} with Dr. {doctor}."}

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python booking_logic.py <lead_id> <appointment_time> <doctor>")
        sys.exit(1)
    
    lead_id = sys.argv[1]
    appointment_time = sys.argv[2]
    doctor = sys.argv[3]
    
    result = book_appointment(lead_id, appointment_time, doctor)
    print(json.dumps(result, indent=2))
