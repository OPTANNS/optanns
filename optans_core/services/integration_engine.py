def push_actions(execution_output):

    actions = execution_output["execution_plan"]

    for action in actions:

        if action["action"] == "APPLY_PROMOTION":
            print(f"[API] Apply discount: {action['discount']}")

        elif action["action"] == "REDUCE_STOCK":
            print("[API] Trigger clearance sale")

        elif action["action"] == "REORDER_STOCK":
            print("[API] Reorder inventory")

        elif action["action"] == "FIX_CHANNEL_CONFLICT":
            print("[API] Fix pricing conflict")

        elif action["action"] == "STRATEGIC_DECISION":
            print(f"[API] Decision: {action['value']}")

    return {"status": "pushed"}