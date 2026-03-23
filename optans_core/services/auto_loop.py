# services/auto_loop.py

from services.dynamic_pricing import dynamic_price_engine
from services.channel_protection import channel_protection_engine
from services.promotion_engine import promotion_engine
from services.tradeoff_engine import tradeoff_engine
from services.logger import log_decision
from services.intelligence_layer import intelligence_adjustment
from services.alerts import check_alerts


def run_pricing_cycle(product: dict):

    # =========================
    # DYNAMIC
    # =========================
    dynamic = dynamic_price_engine(
        current_price=product["current_price"],
        optimal_price=product["optimal_price"],
        sales_velocity=product["sales_velocity"],
        stock_level=product["stock_level"],
        min_margin_price=product["min_margin_price"],
        product_id=product["product_id"]
    )

    # =========================
    # INTELLIGENCE
    # =========================
    intelligence = intelligence_adjustment(
        current_price=product["current_price"],
        optimal_price=product["optimal_price"],
        new_price=dynamic["new_price"],
        sales_velocity=product["sales_velocity"],
        stock_level=product["stock_level"]
    )

    # =========================
    # PROTECTION
    # =========================
    protected = channel_protection_engine(
        channel=product["channel"],
        new_price=intelligence["intelligence_price"],
        reseller_price=product.get("reseller_price"),
        min_margin_price=product["min_margin_price"],
    )

    # =========================
    # PROMOTION
    # =========================
    promo = promotion_engine(
        sales_velocity=product["sales_velocity"],
        stock_level=product["stock_level"],
        current_price=protected["final_price"],
        min_margin_price=product["min_margin_price"],
        reseller_price=product.get("reseller_price"),
    )

    # =========================
    # TRADEOFF
    # =========================
    tradeoff = tradeoff_engine(
        promo_price=promo["promo_price"],
        current_price=protected["final_price"],
        reseller_price=product.get("reseller_price"),
        promo_decision=promo["decision"],
    )

    # =========================
    # RESULT
    # =========================
    result = {
        "product_id": product["product_id"],
        "dynamic": dynamic,
        "intelligence": intelligence,
        "protection": protected,
        "promotion": promo,
        "tradeoff": tradeoff
    }

    # =========================
    # LOGGING
    # =========================
    log_decision(result)

    # =========================
    # ALERTS
    # =========================
    alerts = check_alerts(result)
    for alert in alerts:
        print("ALERT:", alert)

    return result


# =========================================
# BATCH PROCESSING
# =========================================
def run_batch(products: list):

    results = []

    for product in products:
        result = run_pricing_cycle(product)
        results.append(result)

    return results