
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import date

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="SalesIQ | Business Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# PREMIUM DARK THEME + HEADER FIX
# =========================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    color-scheme: dark;
    --bg: #090a16;
    --panel: #14152a;
    --purple: #9b7bff;
    --muted: #a5a3c5;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 0% 0%, rgba(124,58,237,.18), transparent 34%),
        radial-gradient(ellipse at 100% 10%, rgba(56,189,248,.07), transparent 28%),
        #090a16 !important;
    color: #f5f3ff !important;
}

/* FIX THE WHITE TOP HEADER */
[data-testid="stHeader"] {
    background: #090a16 !important;
    color: #f5f3ff !important;
}

[data-testid="stToolbar"] {
    background: transparent !important;
}

[data-testid="stDecoration"] {
    background: #090a16 !important;
    height: 0 !important;
}

[data-testid="stStatusWidget"] {
    color: #f5f3ff !important;
}

header {
    background: #090a16 !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    display: block !important;
    visibility: visible !important;
    min-width: 280px !important;
    width: 280px !important;
    background: linear-gradient(180deg, #15142b, #0c0d1b) !important;
    border-right: 1px solid rgba(167,139,250,.22);
}

[data-testid="stSidebar"] > div {
    visibility: visible !important;
}

[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] {
    display: flex !important;
    visibility: visible !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f5f3ff !important;
}

p, label, span {
    color: #e2dff5;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 30px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
}

.brand span {
    color: #a78bfa;
}

.muted {
    color: #a5a3c5;
    font-size: 13px;
}

.hero {
    padding: 28px 30px;
    border-radius: 22px;
    border: 1px solid rgba(167,139,250,.25);
    background:
        radial-gradient(circle at 90% 10%, rgba(139,92,246,.18), transparent 34%),
        linear-gradient(120deg, #20183d, #111426);
    margin-bottom: 24px;
}

.hero-label {
    color: #c4b5fd;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(28px, 3vw, 42px);
    font-weight: 800;
    line-height: 1.2;
    margin: 12px 0;
    color: white;
}

.hero-desc {
    color: #c4c1df;
    font-size: 14px;
    line-height: 1.8;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #191a35, #101122);
    border: 1px solid rgba(167,139,250,.22);
    border-radius: 16px;
    padding: 18px 20px;
    min-height: 115px;
}

[data-testid="stMetricLabel"] {
    color: #b8b5d5 !important;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-weight: 800;
}

[data-testid="stMetricDelta"] {
    color: #a7f3d0 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #7c3aed, #9333ea);
    color: white !important;
    border: 0;
    border-radius: 10px;
    padding: .55rem 1rem;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(100deg, #6d28d9, #7e22ce);
    border: 1px solid #c4b5fd;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #17182c;
    border-color: #373653;
    border-radius: 10px;
}

[data-testid="stFileUploader"] {
    background: rgba(139,92,246,.08);
    border: 1px dashed #7460a8;
    border-radius: 12px;
    padding: 12px;
}

div[data-testid="stPlotlyChart"] {
    background: #111326;
    border: 1px solid rgba(167,139,250,.18);
    border-radius: 16px;
    padding: 8px;
}

[data-testid="stDataFrame"] {
    border: 1px solid rgba(167,139,250,.18);
    border-radius: 12px;
    overflow: hidden;
}

hr {
    border-color: rgba(167,139,250,.2);
}

footer, #MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SAMPLE DATA
# =========================================================
@st.cache_data
def sample_data():
    rng = np.random.default_rng(42)
    n = 700

    products = [
        "Laptop Pro", "Smartphone X", "Wireless Mouse",
        "Keyboard", "Monitor Ultra", "Headphones",
        "Tablet Air", "Smart Watch"
    ]

    prices = {
        "Laptop Pro": 65000,
        "Smartphone X": 42000,
        "Wireless Mouse": 1200,
        "Keyboard": 2200,
        "Monitor Ultra": 18000,
        "Headphones": 3500,
        "Tablet Air": 26000,
        "Smart Watch": 7500
    }

    product = rng.choice(products, n)
    quantity = rng.integers(1, 8, n)
    sales = np.array([prices[p] for p in product]) * quantity
    sales = sales * rng.uniform(.9, 1.1, n)

    category_map = {
        "Laptop Pro": "Computers",
        "Smartphone X": "Mobiles",
        "Wireless Mouse": "Accessories",
        "Keyboard": "Accessories",
        "Monitor Ultra": "Computers",
        "Headphones": "Audio",
        "Tablet Air": "Mobiles",
        "Smart Watch": "Wearables"
    }

    return pd.DataFrame({
        "Order Date": rng.choice(
            pd.date_range("2025-01-01", "2026-10-01", freq="D"), n
        ),
        "Order ID": [f"ORD-{10001+i}" for i in range(n)],
        "Customer": [
            f"Customer {rng.integers(1, 130)}" for _ in range(n)
        ],
        "Region": rng.choice(
            ["West", "North", "South", "East", "Central"], n
        ),
        "Category": [category_map[p] for p in product],
        "Product": product,
        "Quantity": quantity,
        "Sales": np.round(sales, 2),
        "Profit": np.round(sales * rng.uniform(.08, .25, n), 2)
    }).sort_values("Order Date").reset_index(drop=True)


# =========================================================
# DATA NORMALIZATION
# =========================================================
def normalize_data(source):
    df = source.copy()
    df.columns = [str(c).strip() for c in df.columns]

    def detect(names):
        lookup = {str(c).lower(): c for c in df.columns}

        for name in names:
            if name.lower() in lookup:
                return lookup[name.lower()]

        for col in df.columns:
            if any(name.lower() in str(col).lower() for name in names):
                return col

        return None

    sales_col = detect(["sales", "revenue", "amount", "total sales"])
    date_col = detect(["order date", "date", "transaction date"])
    profit_col = detect(["profit", "net profit", "earnings"])
    quantity_col = detect(["quantity", "qty", "units sold"])
    product_col = detect(["product", "item"])
    region_col = detect(["region", "area", "territory", "state"])
    category_col = detect(["category", "segment"])
    customer_col = detect(["customer", "client", "buyer"])

    if sales_col is None:
        numeric = df.select_dtypes(include=np.number).columns.tolist()
        if numeric:
            sales_col = numeric[0]

    if sales_col is None:
        raise ValueError(
            "Sales column not found. Your CSV needs a numeric Sales or Revenue column."
        )

    result = pd.DataFrame(index=df.index)

    if date_col:
        result["Order Date"] = pd.to_datetime(
            df[date_col], errors="coerce"
        )
    else:
        result["Order Date"] = pd.date_range(
            end=pd.Timestamp.today().normalize(),
            periods=len(df),
            freq="D"
        )

    result["Sales"] = pd.to_numeric(
        df[sales_col], errors="coerce"
    ).fillna(0)

    if profit_col:
        result["Profit"] = pd.to_numeric(
            df[profit_col], errors="coerce"
        ).fillna(0)
    else:
        result["Profit"] = result["Sales"] * .15

    if quantity_col:
        result["Quantity"] = pd.to_numeric(
            df[quantity_col], errors="coerce"
        ).fillna(1)
    else:
        result["Quantity"] = 1

    result["Product"] = (
        df[product_col].fillna("Unknown").astype(str)
        if product_col else "All Products"
    )
    result["Region"] = (
        df[region_col].fillna("Unknown").astype(str)
        if region_col else "Unknown"
    )
    result["Category"] = (
        df[category_col].fillna("Other").astype(str)
        if category_col else "Other"
    )
    result["Customer"] = (
        df[customer_col].fillna("Unknown").astype(str)
        if customer_col else "Unknown"
    )

    return result.reset_index(drop=True)


# =========================================================
# HELPER FUNCTIONS
# =========================================================
def money(value):
    value = float(value or 0)

    if abs(value) >= 10_000_000:
        return f"₹{value / 10_000_000:.2f} Cr"
    if abs(value) >= 100_000:
        return f"₹{value / 100_000:.2f} L"
    if abs(value) >= 1_000:
        return f"₹{value / 1_000:.1f}K"

    return f"₹{value:,.0f}"


def style_chart(fig, height=360):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter", color="#e7e4f8"),
        margin=dict(l=20, r=20, t=45, b=25),
        xaxis=dict(gridcolor="rgba(167,139,250,.12)"),
        yaxis=dict(gridcolor="rgba(167,139,250,.12)"),
        legend=dict(orientation="h", y=1.1)
    )
    return fig


# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:
    st.markdown(
        '<div class="brand">Sales<span>IQ</span></div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="muted">BUSINESS INTELLIGENCE PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")
    st.subheader("📂 Data Workspace")

    uploaded = st.file_uploader(
        "Upload CSV dataset",
        type=["csv"],
        key="salesiq_upload"
    )

    if uploaded is not None:
        try:
            original_data = pd.read_csv(uploaded)
            data = normalize_data(original_data)
            source_name = uploaded.name
            st.success("Dataset loaded")
        except Exception as exc:
            st.error(f"CSV error: {exc}")
            original_data = sample_data()
            data = normalize_data(original_data)
            source_name = "Demo dataset"
    else:
        original_data = sample_data()
        data = normalize_data(original_data)
        source_name = "Demo dataset"

    st.caption(f"Source: {source_name}")
    st.caption(f"{len(data):,} records")

    st.markdown("---")
    st.subheader("🧭 Navigation")

    page = st.radio(
        "Choose page",
        [
            "Executive Dashboard",
            "Sales Trends",
            "Product Analysis",
            "Regional Analysis",
            "Profitability",
            "Business Insights",
            "Data Quality",
            "Dataset Explorer"
        ],
        key="salesiq_page",
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.subheader("🎛️ Global Filters")

    valid_dates = data["Order Date"].dropna()

    if not valid_dates.empty:
        min_date = valid_dates.min().date()
        max_date = valid_dates.max().date()
    else:
        min_date = max_date = date.today()

    date_range = st.date_input(
        "Date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    regions = sorted(data["Region"].unique().tolist())
    categories = sorted(data["Category"].unique().tolist())

    chosen_regions = st.multiselect(
        "Regions", regions, default=regions
    )
    chosen_categories = st.multiselect(
        "Categories", categories, default=categories
    )

    st.markdown("---")
    st.caption("SalesIQ · Analytics Workspace")


# =========================================================
# GLOBAL FILTERS
# =========================================================
df = data.copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    df = df[
        df["Order Date"].notna()
        & (df["Order Date"].dt.date >= start_date)
        & (df["Order Date"].dt.date <= end_date)
    ]

df = df[
    df["Region"].isin(chosen_regions)
    & df["Category"].isin(chosen_categories)
].copy()

sales_total = df["Sales"].sum()
profit_total = df["Profit"].sum()
orders = len(df)
units = df["Quantity"].sum()
margin = profit_total / sales_total * 100 if sales_total else 0
average = sales_total / orders if orders else 0


# =========================================================
# PAGE 1 — EXECUTIVE DASHBOARD
# =========================================================
if page == "Executive Dashboard":
    st.markdown("""
    <div class="hero">
        <div class="hero-label">BUSINESS INTELLIGENCE · OVERVIEW</div>
        <div class="hero-title">Your business, in focus.</div>
        <div class="hero-desc">
            Track performance, understand sales patterns, and discover
            opportunities using your business data.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Performance Overview")

    a, b, c, d = st.columns(4)
    a.metric("Total Sales", money(sales_total))
    b.metric("Total Profit", money(profit_total))
    c.metric("Profit Margin", f"{margin:.1f}%")
    d.metric("Transactions", f"{orders:,}")

    a, b, c = st.columns(3)
    a.metric("Units Sold", f"{units:,.0f}")
    b.metric("Average Transaction", money(average))
    c.metric("Products", f"{df['Product'].nunique():,}")

    left, right = st.columns([1.5, 1])

    with left:
        st.subheader("Sales Trend")

        if not df.empty:
            trend = (
                df.dropna(subset=["Order Date"])
                .set_index("Order Date")
                .resample("MS")["Sales"].sum()
                .reset_index()
            )

            fig = px.area(
                trend, x="Order Date", y="Sales",
                color_discrete_sequence=["#9b7bff"]
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )
        else:
            st.info("No data for selected filters.")

    with right:
        st.subheader("Category Mix")

        if not df.empty:
            cat = df.groupby("Category", as_index=False)["Sales"].sum()

            fig = px.pie(
                cat, names="Category", values="Sales", hole=.6,
                color_discrete_sequence=[
                    "#9b7bff", "#38bdf8", "#f472b6",
                    "#34d399", "#fbbf24"
                ]
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )

    left, right = st.columns(2)

    with left:
        st.subheader("Top Products")

        if not df.empty:
            top = df.groupby("Product", as_index=False)["Sales"].sum()
            top = top.nlargest(10, "Sales").sort_values("Sales")

            fig = px.bar(
                top, x="Sales", y="Product", orientation="h",
                color="Sales",
                color_continuous_scale=["#4c1d95", "#9b7bff", "#38bdf8"]
            )
            fig.update_layout(coloraxis_showscale=False)

            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )

    with right:
        st.subheader("Regional Performance")

        if not df.empty:
            regional = df.groupby("Region", as_index=False).agg(
                Sales=("Sales", "sum"),
                Profit=("Profit", "sum")
            )

            st.dataframe(
                regional.style.format({
                    "Sales": "₹{:,.0f}",
                    "Profit": "₹{:,.0f}"
                }),
                use_container_width=True,
                hide_index=True
            )


# =========================================================
# PAGE 2 — SALES TRENDS
# =========================================================
elif page == "Sales Trends":
    st.title("📈 Sales Trends")
    st.caption("Explore how sales and profit change over time.")

    frequency = st.selectbox(
        "Trend frequency", ["Monthly", "Weekly", "Daily"]
    )

    if not df.empty:
        rule = {
            "Monthly": "MS",
            "Weekly": "W",
            "Daily": "D"
        }[frequency]

        trend = (
            df.dropna(subset=["Order Date"])
            .set_index("Order Date")
            .resample(rule)[["Sales", "Profit"]]
            .sum().reset_index()
        )

        fig = px.line(
            trend, x="Order Date", y=["Sales", "Profit"],
            markers=True,
            color_discrete_sequence=["#9b7bff", "#38bdf8"]
        )

        st.plotly_chart(
            style_chart(fig, 430), use_container_width=True
        )
        st.dataframe(trend, use_container_width=True, hide_index=True)
    else:
        st.info("No data matches your filters.")


# =========================================================
# PAGE 3 — PRODUCT ANALYSIS
# =========================================================
elif page == "Product Analysis":
    st.title("🛍️ Product Analysis")
    st.caption("Compare product sales, profit, and quantity.")

    if not df.empty:
        summary = df.groupby(
            ["Product", "Category"], as_index=False
        ).agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )

        summary["Margin %"] = np.where(
            summary["Sales"] != 0,
            summary["Profit"] / summary["Sales"] * 100, 0
        )

        left, right = st.columns(2)

        with left:
            top = summary.nlargest(12, "Sales").sort_values("Sales")

            fig = px.bar(
                top, x="Sales", y="Product", orientation="h",
                color="Category",
                color_discrete_sequence=[
                    "#9b7bff", "#38bdf8", "#f472b6",
                    "#34d399", "#fbbf24"
                ]
            )
            st.plotly_chart(
                style_chart(fig, 430), use_container_width=True
            )

        with right:
            fig = px.scatter(
                summary, x="Sales", y="Profit",
                size="Quantity", color="Category",
                hover_name="Product", size_max=40
            )
            st.plotly_chart(
                style_chart(fig, 430), use_container_width=True
            )

        st.dataframe(
            summary.sort_values("Sales", ascending=False).style.format({
                "Sales": "₹{:,.0f}",
                "Profit": "₹{:,.0f}",
                "Quantity": "{:,.0f}",
                "Margin %": "{:.1f}%"
            }),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Product Report",
            summary.to_csv(index=False).encode("utf-8"),
            "salesiq_product_report.csv",
            "text/csv"
        )
    else:
        st.info("No product data available.")


# =========================================================
# PAGE 4 — REGIONAL ANALYSIS
# =========================================================
elif page == "Regional Analysis":
    st.title("🌍 Regional Analysis")
    st.caption("Compare sales and profit across regions.")

    if not df.empty:
        regional = df.groupby("Region", as_index=False).agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum")
        )

        regional["Margin %"] = np.where(
            regional["Sales"] != 0,
            regional["Profit"] / regional["Sales"] * 100, 0
        )

        left, right = st.columns(2)

        with left:
            fig = px.bar(
                regional.sort_values("Sales"),
                x="Sales", y="Region", orientation="h",
                color="Sales",
                color_continuous_scale=["#4c1d95", "#9b7bff", "#38bdf8"]
            )
            fig.update_layout(coloraxis_showscale=False)

            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )

        with right:
            fig = px.bar(
                regional, x="Region", y="Margin %",
                color_discrete_sequence=["#34d399"]
            )
            st.plotly_chart(
                style_chart(fig), use_container_width=True
            )

        st.dataframe(
            regional.sort_values("Sales", ascending=False),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No regional data available.")


# =========================================================
# PAGE 5 — PROFITABILITY
# =========================================================
elif page == "Profitability":
    st.title("💰 Profitability")
    st.caption("Review profit margins and financial performance.")

    a, b, c = st.columns(3)
    a.metric("Total Sales", money(sales_total))
    b.metric("Total Profit", money(profit_total))
    c.metric("Profit Margin", f"{margin:.2f}%")

    if not df.empty:
        summary = df.groupby("Product", as_index=False).agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )

        summary["Margin %"] = np.where(
            summary["Sales"] != 0,
            summary["Profit"] / summary["Sales"] * 100, 0
        )

        fig = px.bar(
            summary.sort_values("Margin %"),
            x="Margin %", y="Product", orientation="h",
            color="Margin %",
            color_continuous_scale=["#f87171", "#fbbf24", "#34d399"]
        )
        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig, 430), use_container_width=True
        )

        st.dataframe(
            summary.sort_values("Profit", ascending=False),
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "If your CSV does not include Profit, SalesIQ estimates profit at 15% of sales."
    )


# =========================================================
# PAGE 6 — BUSINESS INSIGHTS
# =========================================================
elif page == "Business Insights":
    st.title("💡 Business Insights")
    st.caption("Automatic observations from your selected dataset.")

    if not df.empty:
        product_sales = df.groupby("Product")["Sales"].sum()
        region_sales = df.groupby("Region")["Sales"].sum()
        category_sales = df.groupby("Category")["Sales"].sum()
        product_profit = df.groupby("Product")["Profit"].sum()

        a, b = st.columns(2)
        a.metric("Top Product", product_sales.idxmax())
        b.metric("Top Region", region_sales.idxmax())

        a, b = st.columns(2)
        a.metric("Leading Category", category_sales.idxmax())
        b.metric("Most Profitable Product", product_profit.idxmax())

        st.subheader("Suggested actions")

        if margin < 10:
            st.warning(
                "Profit margin is below 10%. Review costs, pricing, and discounts."
            )
        else:
            st.success(
                "Compare margins across products and regions to identify opportunities."
            )

        top_share = product_sales.max() / sales_total * 100 if sales_total else 0

        if top_share > 40:
            st.warning(
                "One product contributes a large share of sales. Consider diversifying."
            )
        else:
            st.info(
                "Review product performance regularly to maintain a balanced product mix."
            )
    else:
        st.info("No data available to generate insights.")


# =========================================================
# PAGE 7 — DATA QUALITY
# =========================================================
elif page == "Data Quality":
    st.title("🧹 Data Quality")
    st.caption("Inspect missing values, duplicates, and completeness.")

    missing = int(original_data.isna().sum().sum())
    duplicates = int(original_data.duplicated().sum())
    total_cells = original_data.shape[0] * original_data.shape[1]

    completeness = (
        (1 - missing / total_cells) * 100 if total_cells else 100
    )

    a, b, c = st.columns(3)
    a.metric("Missing Cells", f"{missing:,}")
    b.metric("Duplicate Rows", f"{duplicates:,}")
    c.metric("Completeness", f"{completeness:.1f}%")

    quality = pd.DataFrame({
        "Column": original_data.columns.astype(str),
        "Data Type": original_data.dtypes.astype(str).values,
        "Missing Values": original_data.isna().sum().values,
        "Unique Values": original_data.nunique(dropna=True).values,
        "Completeness %": (
            (1 - original_data.isna().mean().values) * 100
        ).round(2)
    })

    fig = px.bar(
        quality.sort_values("Completeness %"),
        x="Completeness %", y="Column", orientation="h",
        range_x=[0, 100],
        color="Completeness %",
        color_continuous_scale=["#f87171", "#fbbf24", "#34d399"]
    )
    fig.update_layout(coloraxis_showscale=False)

    st.plotly_chart(
        style_chart(fig, 430), use_container_width=True
    )

    st.dataframe(quality, use_container_width=True, hide_index=True)

    st.download_button(
        "Download Quality Report",
        quality.to_csv(index=False).encode("utf-8"),
        "salesiq_quality_report.csv",
        "text/csv"
    )


# =========================================================
# PAGE 8 — DATASET EXPLORER
# =========================================================
elif page == "Dataset Explorer":
    st.title("🗂️ Dataset Explorer")
    st.caption("Search, inspect, and export your dataset.")

    a, b, c = st.columns(3)
    a.metric("Rows", f"{len(original_data):,}")
    b.metric("Columns", f"{len(original_data.columns):,}")
    c.metric("Filtered Rows", f"{len(df):,}")

    query = st.text_input(
        "Search dataset",
        placeholder="Search product, region, customer, or any value..."
    )

    view = original_data.copy()

    if query.strip():
        mask = view.astype(str).apply(
            lambda col: col.str.contains(
                query.strip(), case=False, na=False, regex=False
            )
        ).any(axis=1)
        view = view[mask]

    st.caption(f"{len(view):,} matching rows")

    st.dataframe(
        view.head(1000),
        use_container_width=True,
        hide_index=True,
        height=420
    )

    summary = pd.DataFrame({
        "Column": original_data.columns.astype(str),
        "Type": original_data.dtypes.astype(str).values,
        "Non-Null Values": original_data.notna().sum().values,
        "Unique Values": original_data.nunique(dropna=True).values
    })

    st.subheader("Column Summary")
    st.dataframe(summary, use_container_width=True, hide_index=True)

    export_option = st.radio(
        "Export option",
        ["Filtered analytics data", "Original dataset"],
        horizontal=True
    )

    if export_option == "Filtered analytics data":
        export_df = df[
            ["Order Date", "Region", "Category", "Product",
             "Customer", "Quantity", "Sales", "Profit"]
        ].copy()
    else:
        export_df = original_data.copy()

    st.download_button(
        "Download CSV",
        export_df.to_csv(index=False).encode("utf-8"),
        "salesiq_export.csv",
        "text/csv",
        use_container_width=True
    )


# =========================================================
# FOOTER
# =========================================================
st.markdown("---")
st.markdown("""
<div style="text-align:center;padding:12px">
    <div class="brand" style="font-size:22px">
        Sales<span>IQ</span>
    </div>
    <div class="muted">
        Business Intelligence Platform · Python · Streamlit · Pandas · Plotly
    </div>
</div>
""", unsafe_allow_html=True)
