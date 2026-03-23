# services/learning_engine.py

import csv
from collections import defaultdict


# =========================================
# DETECT STUCK SKUs
# =========================================
def detect_stuck_skus(file_path: str = "decision_log.csv", threshold: int = 10):

    sku_decisions = defaultdict(list)

    with open(file_path, mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            sku = row["product_id"]
            decision = row["dynamic_decision"]
            sku_decisions[sku].append(decision)

    stuck_skus = []

    for sku, decisions in sku_decisions.items():
        if len(decisions) >= threshold:

            last_decisions = decisions[-threshold:]

            # if all same → stuck
            if len(set(last_decisions)) == 1:
                stuck_skus.append({
                    "product_id": sku,
                    "stuck_decision": last_decisions[0],
                    "runs": threshold
                })

    return stuck_skus


# =========================================
# OVERRIDE STRATEGY
# =========================================
def get_adjustment_override(product_id: str, stuck_skus: list):

    for sku in stuck_skus:
        if sku["product_id"] == product_id:

            if sku["stuck_decision"] == "SOFT_INCREASE":
                return 3

            if sku["stuck_decision"] == "MODERATE_INCREASE":
                return 5

    return None