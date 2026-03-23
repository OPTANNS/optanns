import pandas as pd
import streamlit as st

st.set_page_config(page_title="OPTANS Dashboard", layout="wide")

st.title("OPTANS Pricing Intelligence Dashboard")

# =========================================
# LOAD DATA
# =========================================
try:
    df = pd.read_csv("decision_log.csv")
except:
    st.error("decision_log.csv not found")
    st.stop()

# =========================================
# CLEAN DATA
# =========================================
df["timestamp"] = pd.to_datetime(df["timestamp"])

# =========================================
# OVERVIEW METRICS
# =========================================
st.subheader("System Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Decisions", len(df))
col2.metric("Unique SKUs", df["product_id"].nunique())
col3.metric("Latest Price", round(df["final_price"].iloc[-1], 2))
col4.metric("Last Update", str(df["timestamp"].iloc[-1]))

# =========================================
# SKU PERFORMANCE
# =========================================
st.subheader("SKU Performance")

avg_price = df.groupby("product_id")["final_price"].mean().reset_index()
avg_price = avg_price.sort_values(by="final_price", ascending=False)

st.dataframe(avg_price, use_container_width=True)

# =========================================
# DECISION DISTRIBUTION
# =========================================
st.subheader("Decision Distribution")

col1, col2 = st.columns(2)

with col1:
    st.write("Dynamic Decisions")
    st.bar_chart(df["dynamic_decision"].value_counts())

with col2:
    st.write("Promotion Decisions")
    st.bar_chart(df["promo_decision"].value_counts())

# =========================================
# SKU FILTER
# =========================================
st.subheader("SKU Deep Dive")

sku = st.selectbox("Select SKU", df["product_id"].unique())

filtered = df[df["product_id"] == sku]

# =========================================
# PRICE TREND
# =========================================
st.write("Price Trend")
st.line_chart(filtered.set_index("timestamp")["final_price"])

# =========================================
# DECISION HISTORY
# =========================================
st.write("Decision History")
st.dataframe(filtered.sort_values(by="timestamp", ascending=False), use_container_width=True)

# =========================================
# ALERTS (NEW)
# =========================================
st.subheader("System Alerts")

alerts = []

for sku_id in df["product_id"].unique():
    sku_data = df[df["product_id"] == sku_id]

    if len(sku_data) >= 5:
        last_decisions = sku_data["dynamic_decision"].tail(5)

        if len(set(last_decisions)) == 1:
            alerts.append(f"{sku_id} is STUCK on {last_decisions.iloc[0]}")

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success("No issues detected")