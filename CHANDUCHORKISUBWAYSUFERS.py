import streamlit as st

# ---- PAGE CONFIG ----
st.set_page_config(page_title="Runner Game Fan Page", page_icon="🏃", layout="wide")

# ---- BACKGROUND COLOR ----
page_bg = """
<style>
body {
    background-color: #1e1f26;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ---- TITLE ----
st.markdown("<h1 style='text-align:center; color:#f7d708;'>RUNNER GAME</h1>", unsafe_a_
