import csv
from services.master_engine import master_decision_engine
from services.execution_engine import execution_engine
from services.integration_engine import push_actions

INPUT_FILE = "data.csv"
OUTPUT_FILE = "results.csv"


def safe_float(value, default=0.0):
    try:
        return float(value)
    except:
        return default


def safe_int(value, default=0):
    try:
        return int(float(value))
    except:
        return default


def run_optans_cycle():

    results = []

    try:
        with open(INPUT_FILE, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:

                data = {
                    "supplier_price": safe_float(row.get("supplier_price")),
                    "freight": safe_float(row.get("freight")),
                    "customs": safe_float(row.get("customs")),
                    "insurance": safe_float(row.get("insurance")),
                    "local_transport": safe_float(row.get("local_transport")),

                    "selling_price": safe_float(row.get("selling_price")),
                    "minimum_price": safe_float(row.get("minimum_price")),

                    "volume": safe_int(row.get("volume")),
                    "minimum_margin": safe_float(row.get("minimum_margin")),
                    "payment_days": safe_int(row.get("payment_days")),

                    "exclusivity_requested": str(row.get("exclusivity_requested")).lower() == "true",
                    "market_demand_score": safe_float(row.get("market_demand_score")),
                    "supply_score": safe_float(row.get("supply_score")),
                    "strategic_score": safe_float(row.get("strategic_score")),
                    "commitment_score": safe_float(row.get("commitment_score")),

                    "inventory_level": safe_int(row.get("inventory_level")),
                    "monthly_sales": safe_int(row.get("monthly_sales")),
                    "average_age_days": safe_int(row.get("average_age_days")),

                    "competitor_price": safe_float(row.get("competitor_price")),

                    "retail_price": safe_float(row.get("retail_price")),
                    "reseller_price": safe_float(row.get("reseller_price")),
                    "minimum_reseller_price": safe_float(row.get("minimum_reseller_price")),

                    "reseller_share": safe_float(row.get("reseller_share")),
                    "average_discount": safe_float(row.get("average_discount"))
                }

                try:
                    master = master_decision_engine(data)
                    execution = execution_engine(master, data)

                    push_actions(execution)

                    final_decision = master["core_decision"]["decision"]["final_decision"]

                    results.append({
                        "sku": row.get("sku", "UNKNOWN"),
                        "price": data["selling_price"],
                        "optimal_price": master["profit"]["optimal_price"],
                        "price_change_pct": master["profit"]["price_change_pct"],
                        "decision": final_decision,
                        "profit": master["profit"]["estimated_profit"]
                    })

                except Exception as e:
                    print(f"[ERROR] Skipped SKU {row.get('sku', 'UNKNOWN')} → {e}")

    except FileNotFoundError:
        print("ERROR: data.csv not found")
        return

    if results:
        with open(OUTPUT_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=results[0].keys())
            writer.writeheader()
            writer.writerows(results)

        print("\n=== RESULTS EXPORTED → results.csv ===")
    else:
        print("No valid data to export")


if __name__ == "__main__":
    run_optans_cycle()