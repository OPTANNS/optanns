import json
from datetime import datetime


LOG_FILE = "optans_log.json"


def log_decision(input_data, output_data):

    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "input": input_data,
        "output": output_data
    }

    try:
        with open(LOG_FILE, "r") as file:
            logs = json.load(file)
    except:
        logs = []

    logs.append(log_entry)

    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=2)

    return {"status": "logged"}