import streamlit as st
import pandas as pd

st.set_page_config(page_title="Shelf-Space Optimizer", layout="wide")

from pathlib import Path

path = next((p for p in ["outputs/scenarios.csv", "scenarios.csv"] if Path(p).exists()), None)
if path is None:
    st.error("scenarios.csv not found in the repo")
    st.stop()
df = pd.read_csv(path)

st.title("Shelf-Space Optimizer")
st.caption(
    "What breaks when a grocery store cuts part of its range? "
    "Instacart 2017 data, ~3.2M orders, ~49.7K products. "
    "'Regular customer' = bought a product 3+ times."
)

cut = st.slider("Share of products cut (%)", 5, 50, 30, step=5)
strategy = st.radio("Which products get cut?", sorted(df.strategy.unique()), horizontal=True)

row = df[(df.strategy == strategy) & (df.cut_pct == cut)].iloc[0]

c1, c2, c3 = st.columns(3)
c1.metric("Items lost", f"{row.pct_items_lost:.2f}%")
c2.metric("Baskets left incomplete", f"{row.pct_baskets_incomplete:.2f}%")
c3.metric("Customers losing a regular item", f"{row.pct_customers_losing_regular:.2f}%")

st.subheader("Strategy comparison at this cut")
st.dataframe(df[df.cut_pct == cut].set_index("strategy"), use_container_width=True)

st.subheader("How the cost grows with the cut")
metric_names = {
    "Items lost": "pct_items_lost",
    "Baskets incomplete": "pct_baskets_incomplete",
    "Customers losing a regular item": "pct_customers_losing_regular",
}
choice = st.selectbox("Measure", list(metric_names))
st.line_chart(df.pivot(index="cut_pct", columns="strategy", values=metric_names[choice]))

st.info(
    "Strategy B shows 0% customers hurt up to a 20% cut because the bottom 20% "
    "of products have no regular buyers by construction. This is not a free cut. "
    "No price data, so 'importance' is based on orders and repeat buying."
)
