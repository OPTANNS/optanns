from services.config import load_config


def strategic_decision_engine(data):

    config = load_config()

    # Basic margin check
    if data["margin"] < data["minimum_margin"]:
        return {
            "final_decision": "REJECT"
        }

    # Exclusivity logic (AUTO-ADJUSTED)
    if data["exclusivity_requested"]:

        if (
            data["commitment_score"] >= config["min_commitment_score"]
            and data["strategic_score"] >= config["min_strategic_score"]
            and data["market_demand_score"] > 70
            and data["supply_score"] > 70
        ):
            return {
                "final_decision": "OFFER_FULL_EXCLUSIVITY"
            }

        else:
            return {
                "final_decision": "OFFER_LIMITED_EXCLUSIVITY"
            }

    # Default accept
    return {
        "final_decision": "ACCEPT"
    }