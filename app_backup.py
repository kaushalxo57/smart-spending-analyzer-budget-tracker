import streamlit as st
from utils.database import create_database, add_expense, get_expenses
from datetime import date

create_database()

st.set_page_config(
    page_title="Smart Spending Analyzer",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Smart Spending Analyzer")

st.subheader("Add Expense")

expense_date = st.date_input("Date", value=date.today())

category = st.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Other"]
)

amount = st.number_input(
    "Amount",
    min_value=0.0,
    step=1.0
)

description = st.text_input("Description")

if st.button("Save Expense"):
    add_expense(
        str(expense_date),
        category,
        amount,
        description
    )

    st.success("Expense Saved Successfully!")
st.subheader("Expense History")

expenses = get_expenses()

if expenses:
    st.table(
        expenses
    )
else:
    st.info("No expenses added yet.")