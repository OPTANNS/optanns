def evaluate_inventory(
    current_stock: int,
    monthly_sales: int,
    average_age_days: int
):

    turnover_ratio = 0
    if monthly_sales > 0:
        turnover_ratio = current_stock / monthly_sales

    # Overstock
    if turnover_ratio > 3 or average_age_days > 90:
        return {
            "inventory_status": "OVERSTOCK",
            "recommended_action": "CLEAR_STOCK"
        }

    # Stock-out risk
    if turnover_ratio < 0.5:
        return {
            "inventory_status": "STOCK_OUT_RISK",
            "recommended_action": "REORDER"
        }

    # Healthy
    return {
        "inventory_status": "HEALTHY",
        "recommended_action": "MAINTAIN"
    }