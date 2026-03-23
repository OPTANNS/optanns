# services/intelligence_layer.py

from typing import Dict


def intelligence_adjustment(
    current_price: float,
    optimal_price: float,
    new_price: float,
    sales_velocity: float,
    stock_level: int
) -> Dict:

    decision = "OK"
    adjusted_price = new_price

    # =========================================
    # RISK CONTROL — LOW DEMAND NEAR OPTIMAL
    # =========================================
    gap_pct = abs(optimal_price - new_price) / optimal_price

    if sales_velocity < 0.3 and gap_pct < 0.1:
        adjusted_price = current_price
        decision = "ROLLBACK_LOW_DEMAND"

    # =========================================
    # OPPORTUNITY PUSH — HIGH DEMAND
    # =========================================
    if sales_velocity > 0.8 and stock_level < 20:
        adjusted_price = new_price * 1.03
        decision = "EXTRA_PUSH_HIGH_DEMAND"

    # =========================================
    # STOCK CLEARANCE
    # =========================================
    if stock_level > 200 and sales_velocity < 0.3:
        decision = "FORCE_CLEARANCE"

    return {
        "intelligence_price": round(adjusted_price, 2),
        "decision": decision
    }