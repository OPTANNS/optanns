from services.logging_engine import log_decision


def execution_engine(master_output, input_data):

    actions = []

    if master_output["promotion"]["promotion_strategy"] != "NO_PROMOTION":
        actions.append({
            "action": "APPLY_PROMOTION",
            "discount": master_output["promotion"]["discount_recommendation"]
        })

    if master_output["inventory"]["inventory_status"] == "OVERSTOCK":
        actions.append({
            "action": "REDUCE_STOCK"
        })

    if master_output["inventory"]["inventory_status"] == "STOCK_OUT_RISK":
        actions.append({
            "action": "REORDER_STOCK"
        })

    if master_output["channel"]["conflict_level"] == "HIGH":
        actions.append({
            "action": "FIX_CHANNEL_CONFLICT"
        })

    if master_output["risk"]["risk_level"] == "HIGH":
        actions.append({
            "action": "REDUCE_RESELLER_DEPENDENCY"
        })

    decision = master_output["core_decision"]["decision"]["final_decision"]

    actions.append({
        "action": "STRATEGIC_DECISION",
        "value": decision
    })

    result = {
        "execution_plan": actions
    }

    # LOG (local, no cost)
    log_decision(input_data, result)

    return result