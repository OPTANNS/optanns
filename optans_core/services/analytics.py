# services/analytics.py

import csv
from collections import defaultdict


def analyze_log(file_path: str = "decision_log.csv"):

    sku_stats = defaultdict(lambda: {
        "count": 0,
        "total_price": 0,
        "decisions": defaultdict(int)
    })

    # ==============================
    # READ LOG
    # ==============================
    with open(file_path, mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            sku = row["product_id"]
            price = float(row["final_price"])
            decision = row["dynamic_decision"]

            sku_stats[sku]["count"] += 1
            sku_stats[sku]["total_price"] += price
            sku_stats[sku]["decisions"][decision] += 1

    results = []

    best_sku = None
    worst_sku = None
    best_price = 0
    worst_price = float("inf")

    # ==============================
    # ANALYZE PER SKU
    # ==============================
    for sku, data in sku_stats.items():
        avg_price = data["total_price"] / data["count"]

        # detect stuck pricing (same decision repeated)
        most_common_decision = max(data["decisions"], key=data["decisions"].get)
        is_stable = data["decisions"][most_common_decision] == data["count"]

        result = {
            "product_id": sku,
            "avg_price": round(avg_price, 2),
            "runs": data["count"],
            "decision_breakdown": dict(data["decisions"]),
            "status": "STABLE" if is_stable else "VARIABLE"
        }

        results.append(result)

        # track best / worst
        if avg_price > best_price:
            best_price = avg_price
            best_sku = sku

        if avg_price < worst_price:
            worst_price = avg_price
            worst_sku = sku

    # ==============================
    # FINAL SUMMARY
    # ==============================
    summary = {
        "total_skus": len(results),
        "best_performing_sku": best_sku,
        "worst_performing_sku": worst_sku
    }

    return {
        "summary": summary,
        "details": results
    }