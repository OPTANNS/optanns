# services/dynamic_pricing.py

from typing import Dict
from services.learning_engine import detect_stuck_skus, get_adjustment_override


def dynamic_price_engine(
    current_price: float,
    optimal_price: float,
    sales_velocity: float,
    stock_level: int,
    min_margin_price: float,
    product_id: str = None
) -> Dict:

    price_gap_pct = ((optimal_price - current_price) / current_price) * 100

    # =========================================
    # BASE LOGIC
    # =========================================
    if price_gap_pct > 15:
        adjustment_pct = 5
    elif price_gap_pct > 5:
        adjustment_pct = 3
    elif price_gap_pct > 0:
        adjustment_pct = 1
    else:
        adjustment_pct = 0

    # =========================================
    # DEMAND / STOCK
    # =========================================
    if sales_velocity < 0.3:
        adjustment_pct = max(adjustment_pct - 2, 0)

    elif sales_velocity > 0.7:
        adjustment_pct += 2

    if stock_level > 100:
        adjustment_pct = max(adjustment_pct - 2, 0)

    elif stock_level < 20:
        adjustment_pct += 2

    # =========================================
    # LEARNING OVERRIDE
    # =========================================
    if product_id:
        try:
            stuck_skus = detect_stuck_skus()
            override = get_adjustment_override(product_id, stuck_skus)

            if override:
                adjustment_pct = max(adjustment_pct, override)
        except:
            pass  # fail-safe (no crash if log not ready)

    # =========================================
    # APPLY
    # =========================================
    new_price = current_price * (1 + adjustment_pct / 100)

    if new_price < min_margin_price:
        new_price = min_margin_price

    # =========================================
    # DECISION TAG
    # =========================================
    if adjustment_pct == 0:
        decision = "HOLD"
    elif adjustment_pct <= 2:
        decision = "SOFT_INCREASE"
    elif adjustment_pct <= 5:
        decision = "MODERATE_INCREASE"
    else:
        decision = "AGGRESSIVE_INCREASE"

    return {
        "current_price": current_price,
        "optimal_price": optimal_price,
        "new_price": round(new_price, 2),
        "adjustment_pct": adjustment_pct,
        "decision": decision,
    }