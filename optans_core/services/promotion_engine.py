from typing import Dict


def promotion_engine(
    sales_velocity: float,
    stock_level: int,
    current_price: float,
    min_margin_price: float,
    reseller_price: float = None,
) -> Dict:

    discount_pct = 0
    decision = "NO_PROMOTION"

    # =========================================
    # LOW SALES
    # =========================================
    if sales_velocity < 0.3:
        discount_pct = 5
        decision = "LOW_SALES_PROMO"

    # =========================================
    # OVERSTOCK
    # =========================================
    if stock_level > 100:
        discount_pct += 5
        decision = "OVERSTOCK_PROMO"

    # =========================================
    # APPLY DISCOUNT
    # =========================================
    new_price = current_price * (1 - discount_pct / 100)

    # =========================================
    # RESELLER PROTECTION
    # =========================================
    if reseller_price and new_price < reseller_price:
        new_price = reseller_price
        decision = "PROMO_BLOCKED_RESELLER"

    # =========================================
    # MARGIN FLOOR
    # =========================================
    if new_price < min_margin_price:
        new_price = min_margin_price
        decision = "PROMO_BLOCKED_MARGIN"

    return {
        "promo_price": round(new_price, 2),
        "discount_pct": discount_pct,
        "decision": decision
    }