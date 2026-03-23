def evaluate_channel_conflict(
    retail_price: float,
    reseller_price: float,
    minimum_reseller_price: float
):

    # Retail undercutting reseller
    if retail_price < reseller_price:
        return {
            "conflict_level": "HIGH",
            "issue": "RETAIL_UNDERCUTTING_RESELLER",
            "recommended_action": "RAISE_RETAIL_PRICE"
        }

    # Reseller selling below allowed floor
    if reseller_price < minimum_reseller_price:
        return {
            "conflict_level": "HIGH",
            "issue": "RESELLER_PRICE_VIOLATION",
            "recommended_action": "ENFORCE_PRICE_POLICY"
        }

    # Tight margin zone (potential conflict)
    if retail_price - reseller_price < retail_price * 0.05:
        return {
            "conflict_level": "MEDIUM",
            "issue": "LOW_CHANNEL_MARGIN_GAP",
            "recommended_action": "INCREASE_PRICE_GAP"
        }

    return {
        "conflict_level": "LOW",
        "issue": "NO_CONFLICT",
        "recommended_action": "MAINTAIN_STRUCTURE"
    }