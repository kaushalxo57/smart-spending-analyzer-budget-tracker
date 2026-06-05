import streamlit as st
import pandas as pd

from utils.database import get_expenses
from utils.analytics import create_dataframe

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Transactions",
    page_icon="💳",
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
# HEADER
# =====================================

st.markdown("""
<div style="
background: linear-gradient(135deg,#0F172A,#1E293B);
padding:25px;
border-radius:20px;
margin-bottom:20px;
">

<h1 style="
color:white;
margin:0;
">
💳 Transaction Manager
</h1>

<p style="
color:#CBD5E1;
font-size:16px;
">
Manage, search and analyze your expenses.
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

    highest_expense = df["Amount"].max()

    # =====================================
    # KPI ROW
    # =====================================

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Transactions",
        total_transactions
    )

    c2.metric(
        "Total Spending",
        f"₹{total_spending:,.0f}"
    )

    c3.metric(
        "Average Expense",
        f"₹{average_expense:,.0f}"
    )

    c4.metric(
        "Largest Expense",
        f"₹{highest_expense:,.0f}"
    )

    st.markdown("---")

    # =====================================
    # FILTERS
    # =====================================

    col1, col2 = st.columns(2)

    with col1:

        search = st.text_input(
            "🔍 Search Description"
        )

    with col2:

        category_filter = st.selectbox(
            "📂 Filter Category",
            ["All"] +
            sorted(
                df["Category"]
                .unique()
                .tolist()
            )
        )

    # =====================================
    # APPLY FILTERS
    # =====================================

    filtered_df = df.copy()

    if search:

        filtered_df = filtered_df[
            filtered_df["Description"]
            .astype(str)
            .str.contains(
                search,
                case=False
            )
        ]

    if category_filter != "All":

        filtered_df = filtered_df[
            filtered_df["Category"]
            == category_filter
        ]

    # =====================================
    # TABLE
    # =====================================

    st.subheader(
        "📋 Transaction Records"
    )

    st.data_editor(
        filtered_df,
        use_container_width=True
    )

    # =====================================
    # CSV EXPORT
    # =====================================

    csv = filtered_df.to_csv(
        index=False
    )

    st.download_button(
        "📥 Export Transactions",
        csv,
        "transactions.csv",
        "text/csv"
    )

    # =====================================
    # RECENT ACTIVITY
    # =====================================

    st.markdown("---")

    st.subheader(
        "🕒 Recent Activity"
    )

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

    st.warning(
        "No transactions available."
    )