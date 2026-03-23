def evaluate_reseller_risk(
    reseller_share: float,
    payment_delay_days: int,
    average_discount: float
):

    risk_score = 0

    if reseller_share > 40:
        risk_score += 2

    if payment_delay_days > 30:
        risk_score += 2

    if average_discount > 0.15:
        risk_score += 2

    if risk_score >= 4:
        return {
            "risk_level": "HIGH",
            "recommended_action": "REDUCE_DEPENDENCY"
        }

    elif risk_score >= 2:
        return {
            "risk_level": "MEDIUM",
            "recommended_action": "MONITOR_RESELLER"
        }

    else:
        return {
            "risk_level": "LOW",
            "recommended_action": "NORMAL_OPERATION"
        }