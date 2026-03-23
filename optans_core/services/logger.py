# services/logger.py

import csv
import os
from datetime import datetime
from services.database import insert_decision


def log_decision(result: dict, file_path: str = "decision_log.csv"):

    timestamp = datetime.now().isoformat()

    # =========================================
    # CSV LOG
    # =========================================
    file_exists = os.path.isfile(file_path)

    with open(file_path, mode="a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "product_id",
                "final_price",
                "dynamic_decision",
                "promo_decision",
                "tradeoff_decision"
            ])

        writer.writerow([
            timestamp,
            result["product_id"],
            result["protection"]["final_price"],
            result["dynamic"]["decision"],
            result["promotion"]["decision"],
            result["tradeoff"]["decision"]
        ])

    # =========================================
    # DATABASE LOG
    # =========================================
    insert_decision((
        timestamp,
        result["product_id"],
        result["protection"]["final_price"],
        result["dynamic"]["decision"],
        result["promotion"]["decision"],
        result["tradeoff"]["decision"]
    ))