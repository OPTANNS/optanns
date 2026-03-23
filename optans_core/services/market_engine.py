def evaluate_market_pressure(
    inventory_level: int,
    monthly_sales: int,
    competitor_price: float,
    our_price: float
):

    pressure_score = 0

    if inventory_level > monthly_sales * 3:
        pressure_score += 2

    if competitor_price < our_price:
        pressure_score += 2

    if monthly_sales < 50:
        pressure_score += 1

    if pressure_score >= 4:
        return {
            "market_pressure": "HIGH",
            "recommended_action": "PROMOTION"
        }

    elif pressure_score >= 2:
        return {
            "market_pressure": "MEDIUM",
            "recommended_action": "MONITOR"
        }

    else:
        return {
            "market_pressure": "LOW",
            "recommended_action": "MAINTAIN_PRICE"
        }