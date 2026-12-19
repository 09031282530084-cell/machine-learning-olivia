import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Olist E-Commerce Dashboard", page_icon="🛒", layout="wide")

DATA_PATH = "data/olist_clean.csv.gz"
BUCKETS = ["Lebih cepat >7 hari", "Tepat waktu / cepat 0-7 hari", "Telat <=7 hari", "Telat >7 hari"]


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["order_purchase_timestamp"])


try:
    df = load_data()
except FileNotFoundError:
    st.error("File data/olist_clean.csv.gz tidak ditemukan. Jalankan notebook sampai bagian 7 terlebih dahulu.")
    st.stop()

st.title("🛒 Olist E-Commerce: From Data to Insight")
st.caption("Dashboard hasil analisis Brazilian E-Commerce Public Dataset (pesanan berstatus delivered).")

# ---------- Sidebar filter ----------
months = sorted(m for m in df["year_month"].unique() if "2017-01" <= m <= "2018-08") or sorted(df["year_month"].unique())
st.sidebar.header("Filter")
if len(months) > 1:
    start, end = st.sidebar.select_slider("Periode", options=months, value=(months[0], months[-1]))
else:
    start = end = months[0]
all_states = sorted(df["customer_state"].dropna().unique())
chosen = st.sidebar.multiselect("State pelanggan", all_states, default=all_states)

f = df[(df["year_month"] >= start) & (df["year_month"] <= end) & (df["customer_state"].isin(chosen))]
if f.empty:
    st.warning("Tidak ada data untuk filter yang dipilih.")
    st.stop()
orders_f = f.drop_duplicates("order_id")

# ---------- KPI ----------
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Pesanan", f"{orders_f['order_id'].nunique():,}")
c2.metric("Total Revenue", f"R$ {f['price'].sum():,.0f}")
c3.metric("Rata-rata Review", f"{orders_f['review_score'].mean():.2f}")
c4.metric("Pesanan Telat", f"{orders_f['is_late'].mean() * 100:.1f}%")

tab1, tab2, tab3, tab4 = st.tabs(["Kategori Produk", "Tren Penjualan", "Pengiriman & Review", "Wilayah"])

# ---------- Tab 1: kategori ----------
with tab1:
    cat = (f.groupby("category")["price"].sum().sort_values(ascending=False).head(10)
           .rename("revenue").reset_index())
    chart = (alt.Chart(cat).mark_bar(color="#2a9d8f")
             .encode(x=alt.X("revenue:Q", title="Revenue (R$)"),
                     y=alt.Y("category:N", sort="-x", title=None),
                     tooltip=["category", alt.Tooltip("revenue:Q", format=",.0f")])
             .properties(height=380))
    st.subheader("Top 10 Kategori berdasarkan Revenue")
    st.altair_chart(chart)
    share = cat["revenue"].iloc[0] / f["price"].sum() * 100
    st.info(f"**Insight:** kategori `{cat['category'].iloc[0]}` menyumbang {share:.1f}% dari total revenue pada filter ini.")

# ---------- Tab 2: tren ----------
with tab2:
    monthly = f.groupby("year_month").agg(orders=("order_id", "nunique"), revenue=("price", "sum"))
    col_a, col_b = st.columns(2)
    col_a.subheader("Jumlah Pesanan per Bulan")
    col_a.line_chart(monthly["orders"])
    col_b.subheader("Revenue per Bulan (R$)")
    col_b.line_chart(monthly["revenue"])
    peak = monthly["orders"].idxmax()
    st.info(f"**Insight:** puncak pesanan terjadi pada **{peak}** ({monthly['orders'].max():,} pesanan).")

# ---------- Tab 3: pengiriman vs review ----------
with tab3:
    rev = (orders_f.dropna(subset=["review_score"]).groupby("delay_bucket")["review_score"]
           .mean().rename("avg_review").reset_index())
    chart = (alt.Chart(rev).mark_bar(color="#e9c46a")
             .encode(x=alt.X("delay_bucket:N", sort=BUCKETS, title=None, axis=alt.Axis(labelAngle=-20)),
                     y=alt.Y("avg_review:Q", title="Rata-rata review", scale=alt.Scale(domain=[0, 5])),
                     tooltip=["delay_bucket", alt.Tooltip("avg_review:Q", format=".2f")])
             .properties(height=380))
    st.subheader("Rata-rata Review berdasarkan Ketepatan Pengiriman")
    st.altair_chart(chart)
    on_time = orders_f.loc[~orders_f["is_late"], "review_score"].mean()
    late = orders_f.loc[orders_f["is_late"], "review_score"].mean()
    if pd.notna(on_time) and pd.notna(late):
        st.info(f"**Insight:** pesanan tepat waktu mendapat rata-rata review **{on_time:.2f}**, "
                f"sedangkan pesanan telat **{late:.2f}**.")

# ---------- Tab 4: wilayah ----------
with tab4:
    state = (orders_f.groupby("customer_state").agg(avg_days=("delivery_days", "mean"), n=("order_id", "count"))
             .reset_index())
    state = state[state["n"] >= 30] if (state["n"] >= 30).any() else state
    state = state.sort_values("avg_days", ascending=False).head(10)
    chart = (alt.Chart(state).mark_bar(color="#8ab17d")
             .encode(x=alt.X("avg_days:Q", title="Rata-rata hari pengiriman"),
                     y=alt.Y("customer_state:N", sort="-x", title="State"),
                     tooltip=["customer_state", alt.Tooltip("avg_days:Q", format=".1f"), "n"])
             .properties(height=380))
    st.subheader("10 State dengan Pengiriman Terlama")
    st.altair_chart(chart)
    st.info(f"**Insight:** state **{state['customer_state'].iloc[0]}** memiliki rata-rata pengiriman terlama "
            f"({state['avg_days'].iloc[0]:.1f} hari).")
