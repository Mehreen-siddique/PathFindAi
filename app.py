"""
Entry point for PathFindAI Application.
Run with: streamlit run app.py
"""
import streamlit as st
from src.module1_outreach.ui_module1 import render

# Must be the first Streamlit call
st.set_page_config(
    page_title="PathFindAI — AI Job Search Co-Pilot",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

if __name__ == "__main__":
    render()
