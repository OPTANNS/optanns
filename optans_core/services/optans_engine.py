from services.strategic_engine import strategic_decision_engine


def optans_decision_engine(data):

    total_cost = (
        data["supplier_price"]
        + data["freight"]
        + data["customs"]
        + data["insurance"]
        + data["local_transport"]
    )

    margin = ((data["selling_price"] - total_cost) / data["selling_price"]) * 100

    strategic_input = {
        "price": data["selling_price"],
        "minimum_price": data["minimum_price"],
        "volume": data["volume"],
        "margin": margin,
        "minimum_margin": data["minimum_margin"],
        "payment_days": data["payment_days"],
        "exclusivity_requested": data["exclusivity_requested"],
        "market_demand_score": data["market_demand_score"],
        "supply_score": data["supply_score"],
        "strategic_score": data["strategic_score"],
        "commitment_score": data["commitment_score"]
    }

    decision = strategic_decision_engine(strategic_input)

    return {
        "total_landed_cost": round(total_cost, 2),
        "calculated_margin": round(margin, 2),
        "decision": decision
    }