import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import get_expenses
from utils.analytics import create_dataframe

st.set_page_config(
    page_title="Analytics",
    page_icon="📈",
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
background: linear-gradient(135deg,#F59E0B,#EA580C);
padding:25px;
border-radius:20px;
margin-bottom:20px;
">

<h1 style="color:white;">
📈 Analytics Center
</h1>

<p style="color:white;">
Advanced spending insights and trends.
</p>

</div>
""",
unsafe_allow_html=True)

expenses = get_expenses()

if expenses:

    df = create_dataframe(expenses)

    df["Date"] = pd.to_datetime(df["Date"])

    df["Month"] = df["Date"].dt.strftime("%Y-%m")

    monthly = (
        df.groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )

    st.subheader(
        "Monthly Spending"
    )

    fig = px.bar(
        monthly,
        x="Month",
        y="Amount",
        text_auto=True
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

    st.subheader(
        "Category Breakdown"
    )

    category_df = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    pie = px.pie(
        category_df,
        names="Category",
        values="Amount",
        hole=0.6
    )

    pie.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

else:

    st.warning(
        "No expense data available."
    )