import streamlit as st

from utils.auth import (
    create_users_table,
    register_user,
    login_user
)

st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)

create_users_table()

st.title(
    "🔐 Smart Spending Login"
)

tab1, tab2 = st.tabs(
    [
        "Login",
        "Register"
    ]
)

with tab1:

    username = st.text_input(
        "Username",
        key="login_user"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_pass"
    )

    if st.button(
        "Login"
    ):

        user = login_user(
            username,
            password
        )

        if user:

            st.session_state[
                "logged_in"
            ] = True

            st.success(
                "Login Successful"
            )

        else:

            st.error(
                "Invalid Credentials"
            )

with tab2:

    new_user = st.text_input(
        "New Username"
    )

    new_pass = st.text_input(
        "New Password",
        type="password"
    )

    if st.button(
        "Register"
    ):

        success = register_user(
            new_user,
            new_pass
        )

        if success:

            st.success(
                "Account Created"
            )

        else:

            st.error(
                "Username Exists"
            )