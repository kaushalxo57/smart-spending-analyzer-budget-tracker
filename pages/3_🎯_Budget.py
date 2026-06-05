import streamlit as st

from utils.database import get_expenses
from utils.analytics import create_dataframe

st.set_page_config(
    page_title="Budget Center",
    page_icon="🎯",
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
background: linear-gradient(135deg,#059669,#10B981);
padding:25px;
border-radius:20px;
margin-bottom:20px;
">

<h1 style="color:white;">
🎯 Budget Center
</h1>

<p style="color:white;">
Monitor spending and financial health.
</p>

</div>
""",
unsafe_allow_html=True)

expenses = get_expenses()

if expenses:

    df = create_dataframe(expenses)

    total_spending = df["Amount"].sum()

    budget = st.slider(
        "Monthly Budget",
        1000,
        100000,
        25000
    )

    remaining = budget - total_spending

    utilization = min(
        (total_spending / budget) * 100,
        100
    )

    health_score = max(
        0,
        100 - utilization
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Budget",
        f"₹{budget:,.0f}"
    )

    c2.metric(
        "Spent",
        f"₹{total_spending:,.0f}"
    )

    c3.metric(
        "Remaining",
        f"₹{remaining:,.0f}"
    )

    c4.metric(
        "Health Score",
        f"{health_score:.0f}/100"
    )

    st.markdown("---")

    st.subheader("Budget Utilization")

    st.progress(utilization / 100)

    st.metric(
        "Utilization",
        f"{utilization:.1f}%"
    )

    if utilization < 70:

        st.success(
            "Excellent budget management."
        )

    elif utilization < 90:

        st.warning(
            "Monitor your spending closely."
        )

    else:

        st.error(
            "Budget limit nearly reached."
        )

else:

    st.warning(
        "No expense data available."
    )