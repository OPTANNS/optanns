def simulate_reseller_negotiation(price: float, minimum_price: float):

    scenarios = []

    if price < minimum_price:
        scenarios.append({
            "scenario": "low_offer",
            "reseller_action": "push_discount",
            "optans_response": "REJECT"
        })

    elif price < minimum_price * 1.05:
        scenarios.append({
            "scenario": "borderline_offer",
            "reseller_action": "ask_extra_discount",
            "optans_response": "COUNTER_OFFER"
        })

    else:
        scenarios.append({
            "scenario": "acceptable_offer",
            "reseller_action": "close_deal",
            "optans_response": "ACCEPT"
        })

    return scenarios