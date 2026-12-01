import os
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Sales Analytics | Executive Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# PREMIUM CSS
# =========================================================
st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden;}

.stApp {
    background:
        radial-gradient(circle at 0% 0%, rgba(99,102,241,.08), transparent 28%),
        radial-gradient(circle at 100% 0%, rgba(14,165,233,.07), transparent 28%),
        #f6f8fc;
}

.block-container {
    max-width: 1500px;
    padding-top: 1.4rem;
    padding-bottom: 3rem;
}

.hero {
    position:relative;
    overflow:hidden;
    padding:40px 46px;
    border-radius:28px;
    margin-bottom:22px;
    background:linear-gradient(135deg,#0b1228 0%,#1e1b4b 52%,#3730a3 100%);
    box-shadow:0 24px 60px rgba(15,23,42,.18);
}

.hero:before {
    content:"";
    position:absolute;
    width:330px;
    height:330px;
    right:-95px;
    top:-180px;
    border-radius:50%;
    background:rgba(129,140,248,.16);
}

.hero:after {
    content:"";
    position:absolute;
    width:240px;
    height:240px;
    right:90px;
    bottom:-190px;
    border-radius:50%;
    background:rgba(56,189,248,.10);
}

.hero-content {
    position:relative;
    z-index:2;
}

.hero-badge {
    display:inline-block;
    padding:8px 13px;
    border:1px solid rgba(255,255,255,.17);
    border-radius:999px;
    color:#e0e7ff;
    background:rgba(255,255,255,.08);
    font-size:11px;
    font-weight:850;
    letter-spacing:.9px;
}

.hero h1 {
    color:#fff;
    font-size:42px;
    line-height:1.12;
    margin:16px 0 10px;
    font-weight:900;
    letter-spacing:-1.3px;
}

.hero p {
    color:#c7d2fe;
    font-size:16px;
    max-width:850px;
    line-height:1.7;
    margin:0;
}

.section-title {
    color:#0f172a;
    font-size:23px;
    font-weight:850;
    margin:26px 0 14px;
}

.kpi {
    position:relative;
    overflow:hidden;
    min-height:137px;
    padding:20px;
    background:#fff;
    border:1px solid #e2e8f0;
    border-radius:20px;
    box-shadow:0 8px 25px rgba(15,23,42,.06);
    transition:.2s ease;
}

.kpi:hover {
    transform:translateY(-3px);
    box-shadow:0 16px 34px rgba(15,23,42,.10);
}

.kpi:before {
    content:"";
    position:absolute;
    left:0;
    top:0;
    width:100%;
    height:4px;
    background:linear-gradient(90deg,#4f46e5,#7c3aed,#0ea5e9);
}

.kpi-label {
    color:#64748b;
    font-size:11px;
    font-weight:850;
    text-transform:uppercase;
    letter-spacing:.8px;
}

.kpi-value {
    color:#0f172a;
    font-size:28px;
    font-weight:900;
    margin-top:9px;
}

.kpi-sub {
    color:#64748b;
    font-size:12px;
    margin-top:7px;
}

.metric-box {
    background:#fff;
    border:1px solid #e2e8f0;
    border-radius:18px;
    padding:18px 20px;
    box-shadow:0 7px 22px rgba(15,23,42,.05);
    margin-bottom:14px;
}

.metric-title {
    font-size:11px;
    color:#64748b;
    font-weight:850;
    text-transform:uppercase;
    letter-spacing:.7px;
}

.metric-main {
    font-size:23px;
    color:#0f172a;
    font-weight:900;
    margin-top:5px;
}

.metric-note {
    font-size:12px;
    color:#64748b;
    margin-top:4px;
}

.insight {
    background:#fff;
    border:1px solid #e2e8f0;
    border-radius:18px;
    padding:19px 20px;
    margin-bottom:13px;
    box-shadow:0 7px 22px rgba(15,23,42,.05);
}

.insight h4 {
    margin:0 0 7px;
    color:#1e1b4b;
    font-size:16px;
}

.insight p {
    margin:0;
    color:#475569;
    line-height:1.6;
    font-size:14px;
}

.badge-good {
    display:inline-block;
    padding:6px 10px;
    border-radius:999px;
    background:#ecfdf5;
    color:#047857;
    font-size:11px;
    font-weight:850;
}

.badge-watch {
    display:inline-block;
    padding:6px 10px;
    border-radius:999px;
    background:#fff7ed;
    color:#c2410c;
    font-size:11px;
    font-weight:850;
}

.status {
    padding:11px 14px;
    border-radius:12px;
    background:#eef2ff;
    color:#3730a3;
    font-size:13px;
    font-weight:700;
    margin-bottom:12px;
}

section[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#0f172a,#111827 55%,#1e1b4b);
}

section[data-testid="stSidebar"] * {
    color:#f8fafc;
}

section[data-testid="stSidebar"] hr {
    border-color:rgba(255,255,255,.12);
}

.stTabs [data-baseweb="tab-list"] {
    gap:6px;
    padding:6px;
    border-radius:14px;
    background:#e9edff;
}

.stTabs [data-baseweb="tab"] {
    border-radius:10px;
    padding:9px 16px;
    font-weight:750;
    color:#475569;
}

.stTabs [aria-selected="true"] {
    background:#fff;
    color:#312e81;
    box-shadow:0 4px 14px rgba(15,23,42,.08);
}

div[data-testid="stDownloadButton"] button {
    border-radius:10px;
    font-weight:750;
}

.custom-footer {
    margin-top:42px;
    padding:28px;
    text-align:center;
    color:#64748b;
    border-top:1px solid #e2e8f0;
    font-size:13px;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# PATHS
# =========================================================
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)

DATA_DIR = os.path.join(PROJECT_ROOT, "data")
LOCAL_DATA_DIR = os.path.join(CURRENT_DIR, "data")

os.makedirs(DATA_DIR, exist_ok=True)


# =========================================================
# FIND DATASET
# =========================================================
def find_data_file():

    candidates = [
        os.path.join(DATA_DIR, "sales_data_processed.csv"),
        os.path.join(DATA_DIR, "sales_data.csv"),
        os.path.join(CURRENT_DIR, "sales_data_processed.csv"),
        os.path.join(CURRENT_DIR, "sales_data.csv"),
        os.path.join(LOCAL_DATA_DIR, "sales_data_processed.csv"),
        os.path.join(LOCAL_DATA_DIR, "sales_data.csv"),
    ]

    return next(
        (p for p in candidates if os.path.exists(p)),
        None
    )


# =========================================================
# CLEAN DATA
# =========================================================
def clean_columns(df):

    df = df.copy()

    df.columns = (
        df.columns.astype(str)
        .str.replace("*", "", regex=False)
        .str.replace("\\", "", regex=False)
        .str.strip()
    )

    return df


def process_data(df):

    df = clean_columns(df)

    required = [
        "Date",
        "Product",
        "Region",
        "Sales",
        "Profit",
        "Customers"
    ]

    missing = [
        c for c in required
        if c not in df.columns
    ]

    if missing:

        st.error(
            "Missing columns: "
            + ", ".join(missing)
        )

        return None

    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    for c in [
        "Sales",
        "Profit",
        "Customers"
    ]:

        df[c] = pd.to_numeric(
            df[c],
            errors="coerce"
        )

    df = df.dropna(
        subset=required
    ).copy()

    df["Month"] = (
        df["Date"]
        .dt.month_name()
    )

    df["Month_Number"] = (
        df["Date"]
        .dt.month
    )

    df["Quarter"] = (
        "Q"
        + df["Date"]
        .dt.quarter
        .astype(str)
    )

    df["Average_Order_Value"] = np.where(
        df["Customers"] > 0,
        df["Sales"] / df["Customers"],
        0
    )

    return df


def money(value):

    return f"₹{value:,.0f}"


# =========================================================
# CHART STYLE
# =========================================================
def chart_layout(
    fig,
    height=410
):

    fig.update_layout(

        template="plotly_white",

        height=height,

        margin=dict(
            l=20,
            r=20,
            t=55,
            b=20
        ),

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(248,250,252,.8)",

        hovermode="x unified",

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    return fig


# =========================================================
# HERO
# =========================================================
st.markdown("""
<div class="hero">

<div class="hero-content">

<div class="hero-badge">
BUSINESS INTELLIGENCE • SALES PERFORMANCE
</div>

<h1>
📊 Sales Analytics & Business Decision System
</h1>

<p>
Transforming raw sales data into actionable business insights,
performance trends, product intelligence and strategic decisions.
</p>

</div>

</div>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.markdown(
    "## 📊 Analytics Control"
)

st.sidebar.caption(
    "Upload data, refine filters and explore executive insights."
)

st.sidebar.markdown("---")


# =========================================================
# DATA LOADING
# =========================================================
uploaded_file = st.sidebar.file_uploader(
    "📤 Upload Sales CSV",
    type=["csv"]
)

data_file = find_data_file()

if uploaded_file is not None:

    try:

        df = process_data(
            pd.read_csv(uploaded_file)
        )

        if df is not None:

            df.to_csv(
                os.path.join(
                    DATA_DIR,
                    "sales_data_processed.csv"
                ),
                index=False
            )

            st.sidebar.success(
                f"Loaded {len(df):,} records"
            )

    except Exception as e:

        st.error(
            f"Upload error: {e}"
        )

        st.stop()

elif data_file:

    try:

        df = process_data(
            pd.read_csv(data_file)
        )

    except Exception as e:

        st.error(
            f"Dataset loading failed: {e}"
        )

        st.stop()

else:

    st.warning(
        "⚠️ Please upload your Sales CSV file."
    )

    st.stop()


# =========================================================
# DATA STATUS
# =========================================================
st.markdown(
    f"""
    <div class="status">
    📁 Dataset loaded successfully •
    {len(df):,} records available for analysis.
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# FILTERS
# =========================================================
st.sidebar.markdown("---")

st.sidebar.markdown(
    "### 🔎 Dashboard Filters"
)

products = sorted(
    df["Product"]
    .dropna()
    .unique()
    .tolist()
)

regions = sorted(
    df["Region"]
    .dropna()
    .unique()
    .tolist()
)

selected_products = st.sidebar.multiselect(
    "📦 Product",
    products,
    default=products
)

selected_regions = st.sidebar.multiselect(
    "🌍 Region",
    regions,
    default=regions
)


min_date = (
    df["Date"]
    .min()
    .date()
)

max_date = (
    df["Date"]
    .max()
    .date()
)


selected_dates = st.sidebar.date_input(

    "📅 Date Range",

    value=(
        min_date,
        max_date
    ),

    min_value=min_date,

    max_value=max_date
)


if (
    isinstance(
        selected_dates,
        tuple
    )
    and len(selected_dates) == 2
):

    start_date, end_date = selected_dates

else:

    start_date = min_date
    end_date = max_date


# =========================================================
# FILTERED DATA
# =========================================================
filtered_df = df[
    df["Product"].isin(
        selected_products
    )
    &
    df["Region"].isin(
        selected_regions
    )
    &
    (
        df["Date"].dt.date
        >= start_date
    )
    &
    (
        df["Date"].dt.date
        <= end_date
    )
].copy()


if filtered_df.empty:

    st.warning(
        "⚠️ No records match the selected filters."
    )

    st.stop()


st.sidebar.markdown("---")

st.sidebar.caption(
    f"Showing {len(filtered_df):,} "
    f"of {len(df):,} records"
)


# =========================================================
# KPI CALCULATIONS
# =========================================================
total_sales = (
    filtered_df["Sales"]
    .sum()
)

total_profit = (
    filtered_df["Profit"]
    .sum()
)

total_customers = (
    filtered_df["Customers"]
    .sum()
)

total_orders = len(
    filtered_df
)

profit_margin = (

    total_profit
    / total_sales
    * 100

    if total_sales

    else 0
)

avg_order_value = (

    total_sales
    / total_customers

    if total_customers

    else 0
)


# =========================================================
# PRODUCT DATA
# =========================================================
product_data = (

    filtered_df
    .groupby(
        "Product",
        as_index=False
    )
    .agg(

        Sales=("Sales", "sum"),

        Profit=("Profit", "sum"),

        Customers=("Customers", "sum")
    )
)

product_data["Margin"] = np.where(

    product_data["Sales"] > 0,

    product_data["Profit"]
    / product_data["Sales"]
    * 100,

    0
)


# =========================================================
# REGION DATA
# =========================================================
region_data = (

    filtered_df
    .groupby(
        "Region",
        as_index=False
    )
    .agg(

        Sales=("Sales", "sum"),

        Profit=("Profit", "sum"),

        Customers=("Customers", "sum")
    )
)

region_data["Margin"] = np.where(

    region_data["Sales"] > 0,

    region_data["Profit"]
    / region_data["Sales"]
    * 100,

    0
)


# =========================================================
# TOP PERFORMERS
# =========================================================
top_product = product_data.loc[
    product_data["Sales"].idxmax()
]

profit_product = product_data.loc[
    product_data["Profit"].idxmax()
]

top_region = region_data.loc[
    region_data["Sales"].idxmax()
]

profit_region = region_data.loc[
    region_data["Profit"].idxmax()
]

best_margin_product = product_data.loc[
    product_data["Margin"].idxmax()
]


# =========================================================
# EXECUTIVE KPI
# =========================================================
st.markdown(
    '<div class="section-title">'
    '📈 Executive Overview'
    '</div>',
    unsafe_allow_html=True
)


k1, k2, k3, k4, k5 = st.columns(5)


cards = [

    (
        "💰",
        "Total Sales",
        money(total_sales),
        "Revenue generated"
    ),

    (
        "📈",
        "Total Profit",
        money(total_profit),
        "Business contribution"
    ),

    (
        "👥",
        "Customers",
        f"{total_customers:,.0f}",
        "Customer volume"
    ),

    (
        "📊",
        "Profit Margin",
        f"{profit_margin:.2f}%",
        "Profit / sales"
    ),

    (
        "🧾",
        "Avg Order Value",
        money(avg_order_value),
        f"{total_orders:,} records"
    )
]


for col, card in zip(
    [k1, k2, k3, k4, k5],
    cards
):

    icon, label, value, sub = card

    with col:

        st.markdown(

            f"""
            <div class="kpi">

            <div class="kpi-label">
            {icon} {label}
            </div>

            <div class="kpi-value">
            {value}
            </div>

            <div class="kpi-sub">
            {sub}
            </div>

            </div>
            """,

            unsafe_allow_html=True
        )


# =========================================================
# EXECUTIVE SNAPSHOT
# =========================================================
st.markdown(
    '<div class="section-title">'
    '⚡ Executive Snapshot'
    '</div>',
    unsafe_allow_html=True
)


s1, s2, s3, s4 = st.columns(4)


snapshot = [

    (
        "🏆 Top Product",
        str(top_product["Product"]),
        money(top_product["Sales"])
    ),

    (
        "💎 Profit Leader",
        str(profit_product["Product"]),
        money(profit_product["Profit"])
    ),

    (
        "🌍 Top Region",
        str(top_region["Region"]),
        money(top_region["Sales"])
    ),

    (
        "🎯 Best Margin",
        str(best_margin_product["Product"]),
        f'{best_margin_product["Margin"]:.2f}%'
    )
]


for col, data in zip(
    [s1, s2, s3, s4],
    snapshot
):

    title, main, note = data

    with col:

        st.markdown(

            f"""
            <div class="metric-box">

            <div class="metric-title">
            {title}
            </div>

            <div class="metric-main">
            {main}
            </div>

            <div class="metric-note">
            {note}
            </div>

            </div>
            """,

            unsafe_allow_html=True
        )


# =========================================================
# TABS
# =========================================================
tab1, tab2, tab3, tab4 = st.tabs(

    [
        "📊 Executive Overview",
        "📦 Product Intelligence",
        "🌍 Regional Intelligence",
        "💡 Business Decisions"
    ]

)


# =========================================================
# TAB 1
# =========================================================
with tab1:

    st.markdown(
        '<div class="section-title">'
        '📈 Sales & Profit Trend'
        '</div>',
        unsafe_allow_html=True
    )


    daily = (

        filtered_df
        .groupby(
            "Date",
            as_index=False
        )
        .agg(

            Sales=("Sales", "sum"),

            Profit=("Profit", "sum")
        )
        .sort_values("Date")
    )


    fig = go.Figure()


    fig.add_trace(

        go.Scatter(

            x=daily["Date"],

            y=daily["Sales"],

            mode="lines+markers",

            name="Sales",

            line=dict(width=3),

            marker=dict(size=5)
        )
    )


    fig.add_trace(

        go.Scatter(

            x=daily["Date"],

            y=daily["Profit"],

            mode="lines+markers",

            name="Profit",

            line=dict(width=3),

            marker=dict(size=5)
        )
    )


    st.plotly_chart(

        chart_layout(
            fig,
            450
        ),

        use_container_width=True
    )


    c1, c2 = st.columns(2)


    monthly = (

        filtered_df
        .groupby(
            [
                "Month_Number",
                "Month"
            ],
            as_index=False
        )
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .sort_values(
            "Month_Number"
        )
    )


    with c1:

        fig_m = px.bar(

            monthly,

            x="Month",

            y="Sales",

            text_auto=".2s",

            title="📅 Monthly Sales"
        )

        st.plotly_chart(

            chart_layout(
                fig_m,
                380
            ),

            use_container_width=True
        )


    with c2:

        quarter = (

            filtered_df
            .groupby(
                "Quarter",
                as_index=False
            )["Sales"]
            .sum()
        )


        fig_q = px.bar(

            quarter,

            x="Quarter",

            y="Sales",

            text_auto=".2s",

            title="🗓️ Quarterly Sales"
        )


        st.plotly_chart(

            chart_layout(
                fig_q,
                380
            ),

            use_container_width=True
        )


    # HEALTH
    st.markdown(
        "### 📌 Performance Health"
    )


    if profit_margin >= 15:

        health_text = (
            "Strong profitability relative to sales."
        )

        badge = "GOOD"

        badge_class = "badge-good"

    else:

        health_text = (
            "Profitability needs attention; "
            "review pricing, costs and product mix."
        )

        badge = "WATCH"

        badge_class = "badge-watch"


    st.markdown(

        f"""
        <div class="insight">

        <h4>
        Overall Business Health

        <span class="{badge_class}">
        {badge}
        </span>

        </h4>

        <p>
        {health_text}
        Current margin is
        <b>{profit_margin:.2f}%</b>,
        with total revenue of
        <b>{money(total_sales)}</b>.
        </p>

        </div>
        """,

        unsafe_allow_html=True
    )


# =========================================================
# TAB 2 PRODUCT
# =========================================================
with tab2:

    st.markdown(
        '<div class="section-title">'
        '📦 Product Intelligence'
        '</div>',
        unsafe_allow_html=True
    )


    p1, p2 = st.columns(2)


    with p1:

        fig = px.bar(

            product_data.sort_values(
                "Sales",
                ascending=False
            ),

            x="Product",

            y="Sales",

            text_auto=".2s",

            title="💰 Sales by Product"
        )


        st.plotly_chart(

            chart_layout(fig),

            use_container_width=True
        )


    with p2:

        fig = px.bar(

            product_data.sort_values(
                "Profit",
                ascending=False
            ),

            x="Product",

            y="Profit",

            text_auto=".2s",

            title="📈 Profit by Product"
        )


        st.plotly_chart(

            chart_layout(fig),

            use_container_width=True
        )


    p3, p4 = st.columns(2)


    with p3:

        fig = px.pie(

            product_data,

            names="Product",

            values="Sales",

            hole=.55,

            title="📊 Sales Mix"
        )


        st.plotly_chart(

            chart_layout(
                fig,
                400
            ),

            use_container_width=True
        )


    with p4:

        margin_df = product_data.sort_values(
            "Margin",
            ascending=False
        )


        fig = px.bar(

            margin_df,

            x="Product",

            y="Margin",

            text="Margin",

            title="🎯 Profit Margin by Product"
        )


        fig.update_traces(
            texttemplate="%{text:.1f}%"
        )


        st.plotly_chart(

            chart_layout(
                fig,
                400
            ),

            use_container_width=True
        )


    st.markdown(
        "### Product Performance Table"
    )


    display_product = product_data.copy()

    display_product["Sales"] = (
        display_product["Sales"]
        .round(0)
    )

    display_product["Profit"] = (
        display_product["Profit"]
        .round(0)
    )

    display_product["Margin"] = (
        display_product["Margin"]
        .round(2)
    )


    st.dataframe(

        display_product,

        use_container_width=True,

        hide_index=True
    )


# =========================================================
# TAB 3 REGION
# =========================================================
with tab3:

    st.markdown(
        '<div class="section-title">'
        '🌍 Regional Intelligence'
        '</div>',
        unsafe_allow_html=True
    )


    r1, r2 = st.columns(2)


    with r1:

        fig = px.bar(

            region_data.sort_values(
                "Sales",
                ascending=False
            ),

            x="Region",

            y="Sales",

            text_auto=".2s",

            title="💰 Sales by Region"
        )


        st.plotly_chart(

            chart_layout(fig),

            use_container_width=True
        )


    with r2:

        fig = px.bar(

            region_data.sort_values(
                "Profit",
                ascending=False
            ),

            x="Region",

            y="Profit",

            text_auto=".2s",

            title="📈 Profit by Region"
        )


        st.plotly_chart(

            chart_layout(fig),

            use_container_width=True
        )


    fig = px.scatter(

        region_data,

        x="Sales",

        y="Profit",

        size="Customers",

        text="Region",

        title="🎯 Sales vs Profit — Regional Performance"
    )


    fig.update_traces(
        textposition="top center"
    )


    st.plotly_chart(

        chart_layout(
            fig,
            430
        ),

        use_container_width=True
    )


    st.dataframe(

        region_data,

        use_container_width=True,

        hide_index=True
    )


# =========================================================
# TAB 4 BUSINESS DECISIONS
# =========================================================
with tab4:

    st.markdown(
        '<div class="section-title">'
        '💡 Business Decision Center'
        '</div>',
        unsafe_allow_html=True
    )


    monthly_insight = (

        filtered_df
        .groupby(
            [
                "Month_Number",
                "Month"
            ],
            as_index=False
        )["Sales"]
        .sum()
        .sort_values(
            "Sales",
            ascending=False
        )
    )


    best_month = monthly_insight.iloc[0]


    weakest_product = product_data.loc[
        product_data["Profit"].idxmin()
    ]


    weakest_region = region_data.loc[
        region_data["Profit"].idxmin()
    ]


    insights = [

        (
            "🏆 Best Selling Product",

            f'{top_product["Product"]} generated '
            f'the highest sales of '
            f'{money(top_product["Sales"])}. '
            f'Consider protecting availability '
            f'and maintaining visibility.'
        ),

        (
            "💰 Most Profitable Product",

            f'{profit_product["Product"]} generated '
            f'the highest profit of '
            f'{money(profit_product["Profit"])}. '
            f'This product deserves priority '
            f'in profitable growth initiatives.'
        ),

        (
            "🌍 Strongest Region",

            f'{top_region["Region"]} generated '
            f'the highest regional sales of '
            f'{money(top_region["Sales"])}. '
            f'Review what is working in this '
            f'market and replicate it where possible.'
        ),

        (
            "📅 Best Performing Month",

            f'{best_month["Month"]} recorded '
            f'the highest sales of '
            f'{money(best_month["Sales"])}. '
            f'Use this period as a benchmark '
            f'for future campaigns.'
        ),

        (
            "⚠️ Watch Area",

            f'{weakest_product["Product"]} currently '
            f'has the lowest product profit at '
            f'{money(weakest_product["Profit"])}. '
            f'Review pricing, discounting and '
            f'cost structure.'
        ),

        (
            "🎯 Recommended Action",

            f'Prioritize {top_product["Product"]} '
            f'and {top_region["Region"]}, while '
            f'monitoring {weakest_product["Product"]} '
            f'and {weakest_region["Region"]}. '
            f'Revenue growth should be evaluated '
            f'together with margin.'
        )
    ]


    for title, text in insights:

        st.markdown(

            f"""
            <div class="insight">

            <h4>
            {title}
            </h4>

            <p>
            {text}
            </p>

            </div>
            """,

            unsafe_allow_html=True
        )


# =========================================================
# DATA EXPLORER
# =========================================================
st.markdown(
    '<div class="section-title">'
    '📋 Dataset Explorer'
    '</div>',
    unsafe_allow_html=True
)


st.markdown(

    f"""
    <div class="status">
    Showing {len(filtered_df):,}
    filtered records from
    {len(df):,}
    total records.
    </div>
    """,

    unsafe_allow_html=True
)


st.dataframe(

    filtered_df,

    use_container_width=True,

    hide_index=True
)


# =========================================================
# DOWNLOAD
# =========================================================
csv_data = (
    filtered_df
    .to_csv(index=False)
    .encode("utf-8")
)


st.download_button(

    "⬇️ Download Filtered Dataset",

    data=csv_data,

    file_name="sales_data_filtered.csv",

    mime="text/csv"
)


# =========================================================
# FOOTER
# =========================================================
st.markdown("""

<div class="custom-footer">

<b>
📊 Sales Analytics & Business Decision System
</b>

<br>

Executive Business Intelligence Dashboard

<br>

Python • Pandas • Plotly • Streamlit

</div>

""", unsafe_allow_html=True)