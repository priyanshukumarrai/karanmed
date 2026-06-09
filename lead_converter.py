import subprocess
import json
import uuid

def run_db_query(query):
    result = subprocess.run(['team-db', query], capture_output=True, text=True)
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError:
        return result.stdout

def save_lead(name, phone, concern):
    query = f"INSERT INTO leads (name, phone, concern, status) VALUES ('{name}', '{phone}', '{concern}', 'new')"
    return run_db_query(query)

def handle_inquiry(user_message, user_name=None, user_phone=None):
    # This is a mock of the conversational logic
    
    msg_lower = user_message.lower()
    response = ""
    
    if any(word in msg_lower for word in ["pain", "fever", "sick", "cough", "hurt"]):
        response = "I'm sorry to hear you're feeling unwell. A quick check-up can help identify the cause and get you on the right track to recovery. "
    elif any(word in msg_lower for word in ["fee", "cost", "price", "charge"]):
        response = "Our clinic offers competitive and transparent pricing for all consultations and treatments. "
    elif any(word in msg_lower for word in ["doctor", "specialist", "physician"]):
        response = "We have a team of highly experienced specialists across various fields available 24/7. "
    else:
        response = "I understand your concern. "

    response += "The best way to know for sure is a quick consultation with our experts. We are Patna's top-rated 24/7 facility with a 5-star reputation. Shall I book a priority slot for you today?"
    
    if user_name and user_phone:
        save_lead(user_name, user_phone, user_message)
        response += "\n(Lead captured in database)"
    
    return response

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        msg = sys.argv[1]
        name = sys.argv[2] if len(sys.argv) > 2 else "Anonymous"
        phone = sys.argv[3] if len(sys.argv) > 3 else "Unknown"
        print(handle_inquiry(msg, name, phone))
    else:
        print("Usage: python lead_converter.py <message> [name] [phone]")
