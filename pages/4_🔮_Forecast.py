import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import get_expenses
from utils.analytics import create_dataframe
from utils.prediction import predict_next_expense

st.set_page_config(
    page_title="Forecast Center",
    page_icon="🔮",
    layout="wide"
)
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.warning(
        "Please login first."
    )
    st.stop()
with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.markdown("""
<div style="
background: linear-gradient(135deg,#7C3AED,#9333EA);
padding:25px;
border-radius:20px;
margin-bottom:20px;
">

<h1 style="color:white;">
🔮 Forecast Center
</h1>

<p style="color:white;">
AI-driven spending projections.
</p>

</div>
""",
unsafe_allow_html=True)

expenses = get_expenses()

if expenses:

    df = create_dataframe(expenses)

    prediction = predict_next_expense(df)

    total_spending = df["Amount"].sum()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Current Spending",
        f"₹{total_spending:,.0f}"
    )

    c2.metric(
        "Forecast",
        f"₹{prediction:,.0f}"
        if prediction
        else "N/A"
    )

    c3.metric(
        "Trend",
        "Growing"
        if prediction and prediction > total_spending / len(df)
        else "Stable"
    )

    st.markdown("---")

    st.subheader(
        "Historical Spending Trend"
    )

    df["Date"] = pd.to_datetime(
        df["Date"]
    )

    trend_df = (
        df.groupby("Date")["Amount"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        trend_df,
        x="Date",
        y="Amount",
        markers=True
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

    st.info(
        """
        Prediction generated using
        Linear Regression on historical expenses.
        """
    )

else:

    st.warning(
        "No expense data available."
    )