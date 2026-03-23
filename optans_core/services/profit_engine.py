def optimize_price(data):

    cost = (
        data["supplier_price"]
        + data["freight"]
        + data["customs"]
        + data["insurance"]
        + data["local_transport"]
    )

    current_price = data["selling_price"]
    competitor_price = data["competitor_price"]

    best_price = current_price
    best_profit = 0

    # LIMIT increase → max +10%
    max_price = current_price * 1.10

    # LIMIT decrease → max -5%
    min_price = current_price * 0.95

    for price in range(int(min_price), int(max_price) + 1):

        margin = (price - cost) / price

        # safer demand model
        if price > competitor_price:
            demand_factor = 0.8
        elif price < competitor_price:
            demand_factor = 1.0
        else:
            demand_factor = 0.9

        profit = price * margin * demand_factor

        if profit > best_profit:
            best_profit = profit
            best_price = price

    return {
        "optimal_price": round(best_price, 2),
        "estimated_profit": round(best_profit, 2),
        "price_change_pct": round(((best_price - current_price) / current_price) * 100, 2)
    }