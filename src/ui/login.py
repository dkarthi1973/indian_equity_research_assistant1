'''
Login screen for the Streamlit UI.
'''
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/v1"

def show():
    st.title("Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            response = requests.post(
                f"{API_URL}/token",
                data={"username": username, "password": password}
            )
            if response.status_code == 200:
                st.session_state.token = response.json()["access_token"]
                st.rerun()
            else:
                st.error("Invalid username or password")

    st.markdown("---")
    st.subheader("Create a new account")
    with st.form("signup_form"):
        new_username = st.text_input("New Username")
        new_password = st.text_input("New Password", type="password")
        signup_submitted = st.form_submit_button("Sign Up")

        if signup_submitted:
            response = requests.post(
                f"{API_URL}/users/",
                json={"username": new_username, "password": new_password}
            )
            if response.status_code == 200:
                st.success("Account created successfully! Please log in.")
            else:
                st.error(f"Failed to create account: {response.text}")
