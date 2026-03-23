# services/channel_protection.py

from typing import Dict


def channel_protection_engine(
    channel: str,
    new_price: float,
    reseller_price: float = None,
    min_margin_price: float = 0,
) -> Dict:

    """
    Protects pricing hierarchy:
    - Retail must not undercut reseller
    - Reseller must respect margin floor
    """

    decision = "OK"

    # =========================================
    # RETAIL PROTECTION
    # =========================================
    if channel == "retail" and reseller_price:

        if new_price < reseller_price:
            new_price = reseller_price
            decision = "RAISED_TO_PROTECT_RESELLER"

    # =========================================
    # RESELLER PROTECTION
    # =========================================
    if channel == "reseller":

        if new_price < min_margin_price:
            new_price = min_margin_price
            decision = "RAISED_TO_MARGIN_FLOOR"

    return {
        "final_price": round(new_price, 2),
        "decision": decision
    }