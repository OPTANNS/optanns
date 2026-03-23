from services.optans_engine import optans_decision_engine
from services.market_engine import evaluate_market_pressure
from services.promotion_engine import evaluate_promotion_strategy
from services.inventory_engine import evaluate_inventory
from services.channel_engine import evaluate_channel_conflict
from services.reseller_risk_engine import evaluate_reseller_risk
from services.profit_engine import optimize_price


def master_decision_engine(data):

    optans_result = optans_decision_engine(data)

    market = evaluate_market_pressure(
        inventory_level=data["inventory_level"],
        monthly_sales=data["monthly_sales"],
        competitor_price=data["competitor_price"],
        our_price=data["selling_price"]
    )

    promotion = evaluate_promotion_strategy(
        market_pressure=market["market_pressure"],
        margin=optans_result["calculated_margin"]
    )

    inventory = evaluate_inventory(
        current_stock=data["inventory_level"],
        monthly_sales=data["monthly_sales"],
        average_age_days=data["average_age_days"]
    )

    channel = evaluate_channel_conflict(
        retail_price=data["retail_price"],
        reseller_price=data["reseller_price"],
        minimum_reseller_price=data["minimum_reseller_price"]
    )

    risk = evaluate_reseller_risk(
        reseller_share=data["reseller_share"],
        payment_delay_days=data["payment_days"],
        average_discount=data["average_discount"]
    )

    profit = optimize_price(data)

    return {
        "core_decision": optans_result,
        "market": market,
        "promotion": promotion,
        "inventory": inventory,
        "channel": channel,
        "risk": risk,
        "profit": profit
    }