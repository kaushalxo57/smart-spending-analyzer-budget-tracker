import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image

from utils.database import get_expenses
from utils.analytics import create_dataframe
from utils.prediction import predict_next_expense

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.warning(
        "Please login first."
    )
    st.stop()
# =====================================
# LOAD CSS
# =====================================

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# =====================================
# LOGO
# =====================================

try:
    logo = Image.open("assets/logo.png")
    st.image(
        logo,
        width=80
    )
except:
    pass

# =====================================
# BANNER
# =====================================

st.markdown("""
<div style="
background: linear-gradient(135deg,#2563EB,#7C3AED);
padding:30px;
border-radius:20px;
margin-bottom:20px;
">

<h1 style="
color:white;
margin:0;
">
💰 Smart Spending Analyzer
</h1>

<p style="
color:white;
font-size:18px;
margin-top:10px;
">
Personal Finance Intelligence Platform
</p>

</div>
""",
unsafe_allow_html=True)

# =====================================
# LOAD DATA
# =====================================

expenses = get_expenses()

if expenses:

    df = create_dataframe(expenses)

    total_spending = df["Amount"].sum()

    total_transactions = len(df)

    average_expense = df["Amount"].mean()

    top_category = (
        df.groupby("Category")["Amount"]
        .sum()
        .idxmax()
    )

    prediction = predict_next_expense(df)

    budget = 25000

    health_score = max(
        0,
        100 - (
            total_spending / budget
        ) * 100
    )

    # =====================================
    # KPI CARDS
    # =====================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "💸 Total Spending",
        f"₹{total_spending:,.0f}"
    )

    c2.metric(
        "📈 Forecast",
        f"₹{prediction:,.0f}"
        if prediction
        else "N/A"
    )

    c3.metric(
        "🔥 Top Category",
        top_category
    )

    c4.metric(
        "💚 Health Score",
        f"{health_score:.0f}/100"
    )

    st.markdown("---")

    left, right = st.columns([2,1])

    # =====================================
    # TREEMAP
    # =====================================

    with left:

        category_df = (
            df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        fig = px.treemap(
            category_df,
            path=["Category"],
            values="Amount",
            title="Spending Distribution"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # =====================================
    # INSIGHTS
    # =====================================

    with right:

        st.subheader("📌 Insights")

        st.metric(
            "Transactions",
            total_transactions
        )

        st.metric(
            "Average Expense",
            f"₹{average_expense:,.0f}"
        )

        largest = df["Amount"].max()

        st.metric(
            "Largest Transaction",
            f"₹{largest:,.0f}"
        )

    # =====================================
    # RECENT ACTIVITY
    # =====================================

    st.markdown("---")

    st.subheader("🕒 Recent Activity")

    recent = df.head(5)

    for _, row in recent.iterrows():

        st.markdown(
            f"""
            <div style="
            background:#1E293B;
            padding:15px;
            border-radius:12px;
            margin-bottom:10px;
            ">

            <b>{row['Category']}</b>

            <br>

            ₹{row['Amount']:,.0f}

            <br>

            {row['Description']}

            </div>
            """,
            unsafe_allow_html=True
        )

else:

    st.info(
        "Add some expenses to view dashboard analytics."
    )