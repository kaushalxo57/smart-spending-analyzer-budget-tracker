import streamlit as st
<<<<<<< HEAD
import pandas as pd
import plotly.express as px

from utils.database import (
    create_database,
    add_expense,
    get_expenses
)

from utils.analytics import create_dataframe
from utils.prediction import predict_next_expense

from datetime import date

# ==========================================
# PAGE CONFIG
# ==========================================
=======
>>>>>>> 5f046bf06a15785e91bd12a6cc3c17e6d8daccb9

st.set_page_config(
    page_title="Smart Spending Analyzer",
    page_icon="💰",
    layout="wide"
)
<<<<<<< HEAD
if st.sidebar.button("🚪 Logout"):
    st.session_state.clear()
    st.rerun()

# Rest of your code
with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.warning(
        "Please login from the Login page."
    )
    st.stop()
# ==========================================
# LOAD CSS
# ==========================================

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ==========================================
# DATABASE
# ==========================================

create_database()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("💰 Smart Spending")

st.sidebar.markdown("---")

st.sidebar.markdown("""
### Personal Finance Intelligence Platform

Track expenses

Analyze spending

Manage budgets

Forecast future expenses
""")

st.sidebar.markdown("---")

st.sidebar.success("System Status: Online")

# ==========================================
# HEADER
# ==========================================

st.markdown("""
# 👋 Welcome Back

### Personal Finance Intelligence Platform
""")

st.markdown("---")

# ==========================================
# MAIN LAYOUT
# ==========================================

left, right = st.columns([1, 2])

# ==========================================
# EXPENSE FORM
# ==========================================

with left:

    st.subheader("➕ Add Expense")

    expense_date = st.date_input(
        "Date",
        value=date.today()
    )

    category = st.selectbox(
        "Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment",
            "Other"
        ]
    )

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=1.0
    )

    description = st.text_input(
        "Description"
    )

    if st.button(
        "Save Expense",
        use_container_width=True
    ):

        add_expense(
            str(expense_date),
            category,
            amount,
            description
        )

        st.rerun()

# ==========================================
# DASHBOARD
# ==========================================

with right:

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

        budget_amount = 25000

        health_score = max(
            0,
            100 - (
                total_spending / budget_amount
            ) * 100
        )

        # ==================================
        # KPI ROW
        # ==================================

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "💸 Spending",
            f"₹{total_spending:,.0f}"
        )

        c2.metric(
            "🎯 Budget",
            f"₹{budget_amount:,.0f}"
        )

        c3.metric(
            "🔥 Category",
            top_category
        )

        c4.metric(
            "💚 Health",
            f"{health_score:.0f}/100"
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # ==================================
        # INSIGHT CARD
        # ==================================

        st.info(
            f"""
            📊 Financial Insight

            Highest spending category: {top_category}

            Total transactions: {total_transactions}

            Average expense: ₹{average_expense:,.0f}
            """
        )

        # ==================================
        # TABS
        # ==================================

        tab1, tab2, tab3, tab4 = st.tabs(
            [
                "📋 Transactions",
                "📊 Analytics",
                "📈 Trends",
                "🔮 Forecast"
            ]
        )

        # ==================================
        # TAB 1
        # ==================================

        with tab1:

            st.subheader(
                "Transaction History"
            )

            st.data_editor(
                df,
                use_container_width=True
            )

            csv = df.to_csv(
                index=False
            )

            st.download_button(
                "📥 Export CSV",
                csv,
                "expenses.csv",
                "text/csv"
            )

        # ==================================
        # TAB 2
        # ==================================

        with tab2:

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

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # ==================================
        # TAB 3
        # ==================================

        with tab3:

            df["Date"] = pd.to_datetime(
                df["Date"]
            )

            trend_df = (
                df.groupby("Date")["Amount"]
                .sum()
                .reset_index()
            )

            line_fig = px.line(
                trend_df,
                x="Date",
                y="Amount",
                markers=True,
                title="Expense Trend"
            )

            st.plotly_chart(
                line_fig,
                use_container_width=True
            )

            st.subheader(
                "💰 Budget Monitor"
            )

            monthly_budget = st.slider(
                "Monthly Budget",
                1000,
                100000,
                25000
            )

            remaining = (
                monthly_budget
                - total_spending
            )

            progress = min(
                total_spending
                / monthly_budget,
                1.0
            )

            st.progress(progress)

            if remaining >= 0:

                st.success(
                    f"Remaining Budget: ₹{remaining:,.0f}"
                )

            else:

                st.error(
                    f"Budget Exceeded by ₹{abs(remaining):,.0f}"
                )

        # ==================================
        # TAB 4
        # ==================================

        with tab4:

            st.subheader(
                "Expense Forecast"
            )

            if prediction:

                st.metric(
                    "Predicted Next Expense",
                    f"₹{prediction:,.2f}"
                )

                st.success(
                    """
                    Forecast generated using
                    Linear Regression based
                    on historical expenses.
                    """
                )

            else:

                st.warning(
                    """
                    Add more transactions
                    to generate a prediction.
                    """
                )

    else:

        st.info(
            "Start by adding your first expense."
        )
=======

st.title("💰 Smart Spending Analyzer & Budget Tracker")

st.subheader("Track • Analyze • Save")

st.write("Welcome to your personal finance dashboard.")
>>>>>>> 5f046bf06a15785e91bd12a6cc3c17e6d8daccb9
