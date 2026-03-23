def evaluate_negotiation(offered_price: float, minimum_price: float):

    if offered_price < minimum_price:
        return {
            "decision": "REJECT"
        }

    if offered_price < minimum_price * 1.05:
        counter_price = minimum_price * 1.05

        return {
            "decision": "COUNTER_OFFER",
            "counter_price": round(counter_price, 2)
        }

    return {
        "decision": "ACCEPT"
    }