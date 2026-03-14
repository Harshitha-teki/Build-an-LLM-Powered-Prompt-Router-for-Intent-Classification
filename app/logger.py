import json
from datetime import datetime

def log_interaction(message, intent_data, response):
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "user_message": message,
        "intent": intent_data.get('intent'),
        "confidence": intent_data.get('confidence'),
        "final_response": response
    }
    # This writes to the root folder because of the volume mapping
    with open("route_log.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")