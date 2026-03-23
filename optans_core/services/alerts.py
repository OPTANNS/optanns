# services/alerts.py

def check_alerts(result: dict):

    alerts = []

    if result["tradeoff"]["decision"] == "CONDITIONAL_PROMO":
        alerts.append(f"{result['product_id']} requires negotiation")

    if result["dynamic"]["decision"] == "HOLD":
        alerts.append(f"{result['product_id']} price stagnant")

    return alerts