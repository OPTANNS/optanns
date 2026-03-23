from typing import Dict


def tradeoff_engine(
    promo_price: float,
    current_price: float,
    reseller_price: float,
    promo_decision: str,
) -> Dict:

    decision = "NO_TRADEOFF"
    conditions = []

    # =========================================
    # TRIGGER TRADEOFF IF PROMO BLOCKED
    # =========================================
    if promo_decision == "PROMO_BLOCKED_RESELLER":

        decision = "CONDITIONAL_PROMO"

        conditions = [
            "Increase MOQ (min order quantity)",
            "Faster payment terms (e.g. 7 days)",
            "Bundle SKUs",
            "Limited-time contract"
        ]

    return {
        "final_offer_price": reseller_price if decision != "NO_TRADEOFF" else promo_price,
        "decision": decision,
        "conditions": conditions
    }