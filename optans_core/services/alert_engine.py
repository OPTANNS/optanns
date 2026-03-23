def generate_alerts(master_output):

    alerts = []

    if master_output["inventory"]["inventory_status"] == "OVERSTOCK":
        alerts.append("⚠ Overstock detected")

    if master_output["risk"]["risk_level"] == "HIGH":
        alerts.append("⚠ High reseller risk")

    if master_output["channel"]["conflict_level"] == "HIGH":
        alerts.append("⚠ Channel conflict detected")

    if master_output["promotion"]["promotion_strategy"] == "CLEAR_INVENTORY_PROMOTION":
        alerts.append("⚠ Aggressive promotion triggered")

    return alerts