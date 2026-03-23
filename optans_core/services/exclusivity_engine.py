from typing import Dict


def evaluate_exclusivity(
    requested: bool,
    market_demand_score: float,
    expected_monthly_volume: int,
    offered_margin: float,
    minimum_required_margin: float,
    supply_reliability_score: float,
    strategic_fit_score: float,
    reseller_commitment_score: float,
) -> Dict:
    """
    Exclusivity decision engine.

    Rules:
    - No exclusivity unless explicitly requested
    - Exclusivity only possible if:
        demand is validated,
        margin is sufficient,
        supply reliability is strong,
        strategic fit is strong,
        reseller commitment is real
    - Full exclusivity requires stronger thresholds than limited exclusivity
    """

    if not requested:
        return {
            "decision": "DENY_EXCLUSIVITY",
            "reason": "Exclusivity not requested",
            "exclusivity_level": "none",
        }

    # Hard minimum gates
    if offered_margin < minimum_required_margin:
        return {
            "decision": "DENY_EXCLUSIVITY",
            "reason": "Margin below required threshold",
            "exclusivity_level": "none",
        }

    if market_demand_score < 60:
        return {
            "decision": "DENY_EXCLUSIVITY",
            "reason": "Demand not sufficiently validated",
            "exclusivity_level": "none",
        }

    if supply_reliability_score < 70:
        return {
            "decision": "DENY_EXCLUSIVITY",
            "reason": "Supply reliability too weak",
            "exclusivity_level": "none",
        }

    if reseller_commitment_score < 65:
        return {
            "decision": "DENY_EXCLUSIVITY",
            "reason": "Reseller commitment too weak",
            "exclusivity_level": "none",
        }

    # Full exclusivity threshold
    if (
        market_demand_score >= 85
        and expected_monthly_volume >= 500
        and offered_margin >= minimum_required_margin + 10
        and supply_reliability_score >= 85
        and strategic_fit_score >= 80
        and reseller_commitment_score >= 85
    ):
        return {
            "decision": "OFFER_FULL_EXCLUSIVITY",
            "reason": "All strategic thresholds satisfied for full exclusivity",
            "exclusivity_level": "full",
            "conditions": [
                "Minimum purchase commitment required",
                "Protected territory definition required",
                "Contract duration commitment required",
                "Performance review clause required",
            ],
        }

    # Limited exclusivity threshold
    if (
        market_demand_score >= 70
        and expected_monthly_volume >= 200
        and offered_margin >= minimum_required_margin + 5
        and supply_reliability_score >= 75
        and strategic_fit_score >= 65
        and reseller_commitment_score >= 70
    ):
        return {
            "decision": "OFFER_LIMITED_EXCLUSIVITY",
            "reason": "Sufficient thresholds satisfied for limited exclusivity",
            "exclusivity_level": "limited",
            "conditions": [
                "Volume target required",
                "Time-limited exclusivity period",
                "Non-performance cancels exclusivity",
            ],
        }

    return {
        "decision": "DENY_EXCLUSIVITY",
        "reason": "Thresholds not strong enough for exclusivity",
        "exclusivity_level": "none",
    }