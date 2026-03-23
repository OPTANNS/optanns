from fastapi import FastAPI
from pydantic import BaseModel

from services.dynamic_pricing import dynamic_price_engine
from services.channel_protection import channel_protection_engine
from services.promotion_engine import promotion_engine
from services.tradeoff_engine import tradeoff_engine
from services.auto_loop import run_batch
from services.data_loader import load_products_from_csv
from services.scheduler import start_scheduler
from services.analytics import analyze_log
from services.intelligence_layer import intelligence_adjustment
from services.database import init_db
app = FastAPI()
init_db()

# =========================================
# INPUT MODEL
# =========================================
class DynamicPricingInput(BaseModel):
    current_price: float
    optimal_price: float
    sales_velocity: float
    stock_level: int
    min_margin_price: float


# =========================================
# FULL PIPELINE (WITH INTELLIGENCE)
# =========================================
@app.post("/dynamic-price")
def get_dynamic_price(data: DynamicPricingInput):

    dynamic = dynamic_price_engine(
        current_price=data.current_price,
        optimal_price=data.optimal_price,
        sales_velocity=data.sales_velocity,
        stock_level=data.stock_level,
        min_margin_price=data.min_margin_price,
    )

    # ✅ ADD THIS (MISSING PART)
    intelligence = intelligence_adjustment(
        current_price=data.current_price,
        optimal_price=data.optimal_price,
        new_price=dynamic["new_price"],
        sales_velocity=data.sales_velocity,
        stock_level=data.stock_level
    )

    protected = channel_protection_engine(
        channel="retail",
        new_price=intelligence["intelligence_price"],
        reseller_price=190,
        min_margin_price=data.min_margin_price,
    )

    promo = promotion_engine(
        sales_velocity=data.sales_velocity,
        stock_level=data.stock_level,
        current_price=protected["final_price"],
        min_margin_price=data.min_margin_price,
        reseller_price=190,
    )

    tradeoff = tradeoff_engine(
        promo_price=promo["promo_price"],
        current_price=protected["final_price"],
        reseller_price=190,
        promo_decision=promo["decision"],
    )

    return {
        "dynamic": dynamic,
        "intelligence": intelligence,
        "protection": protected,
        "promotion": promo,
        "tradeoff": tradeoff
    }


# =========================================
# AUTO RUN (CSV)
# =========================================
@app.get("/auto-run")
def auto_run():
    products = load_products_from_csv("products.csv")
    return run_batch(products)


# =========================================
# ANALYTICS
# =========================================
@app.get("/analytics")
def analytics():
    return analyze_log()


# =========================================
# SCHEDULER
# =========================================
@app.get("/start-loop")
def start_loop():
    import threading
    thread = threading.Thread(target=start_scheduler, args=(60,))
    thread.start()
    return {"status": "Scheduler started"}