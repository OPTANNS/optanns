# services/scheduler.py

import time
from services.auto_loop import run_batch
from services.data_loader import load_products_from_csv


def start_scheduler(interval_seconds: int = 60):

    print("Starting OPTANS scheduler...")

    while True:
        try:
            print("Running pricing cycle...")

            products = load_products_from_csv("products.csv")
            results = run_batch(products)

            for r in results:
                print(r)

            print("Cycle complete\n")

            time.sleep(interval_seconds)

        except Exception as e:
            print("Scheduler error:", e)
            time.sleep(interval_seconds)