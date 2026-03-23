from fastapi import FastAPI
import json
from services.learning_engine import analyze_learning, adjust_strategy

app = FastAPI()

LOG_FILE = "optans_log.json"


def load_logs():
    try:
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    except:
        return []


@app.get("/")
def home():
    return {"message": "OPTANS Dashboard Running"}


@app.get("/summary")
def summary():

    logs = load_logs()

    total = len(logs)

    decisions = {}

    for log in logs:
        try:
            d = log["output"]["execution_plan"][-1]["value"]
            decisions[d] = decisions.get(d, 0) + 1
        except:
            pass

    return {
        "total_decisions": total,
        "decision_breakdown": decisions
    }


@app.get("/recent")
def recent():

    logs = load_logs()

    return logs[-5:]


@app.get("/learning")
def learning():

    logs = load_logs()

    insights = analyze_learning(logs)
    adjustment = adjust_strategy(insights)

    return {
        "insights_percent": insights,
        "system_adjustment": adjustment
    }
  