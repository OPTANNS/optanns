import csv

def load_products_from_csv(file_path: str):

    products = []

    with open(file_path, mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            product = {
                "product_id": row["product_id"],
                "current_price": float(row["current_price"]),
                "optimal_price": float(row["optimal_price"]),
                "sales_velocity": float(row["sales_velocity"]),
                "stock_level": int(row["stock_level"]),
                "min_margin_price": float(row["min_margin_price"]),
                "channel": row["channel"],
                "reseller_price": float(row["reseller_price"]),
            }

            products.append(product)

    return products