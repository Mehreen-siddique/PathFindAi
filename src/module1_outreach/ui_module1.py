"""
Streamlit UI for PathFindAI Module 1 (Outreach Engine).
"""
import os
import sys
import streamlit as st

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from src.module1_outreach.cold_message_generator import generate_cold_messages
from src.module1_outreach.linkedin_search_guide import generate_linkedin_guide
from src.common.llm_client import get_client

def render_sidebar():
    """Renders the sidebar with user profile information."""
    st.sidebar.title("👤 My Profile")
    
    try:
        root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
        profile_path = os.path.join(root_dir, "data", "profile.json")
        
        if not os.path.exists(profile_path):
            st.sidebar.error(f"Profile not found at {profile_path}. Please create data/profile.json.")
            return
            
        import json
        with open(profile_path, 'r', encoding='utf-8') as f:
            profile = json.load(f)
            
        st.sidebar.markdown(f"**Name:** {profile.get('name', 'N/A')}")
        st.sidebar.markdown(f"**Location:** {profile.get('location', 'N/A')}")
        st.sidebar.markdown(f"**Open to Remote:** {'Yes' if profile.get('open_to_remote') else 'No'}")
        
        st.sidebar.markdown("**Target Roles:**")
        for role in profile.get('target_roles', []):
            st.sidebar.markdown(f"- {role}")
            
        st.sidebar.markdown("**Projects:**")
        for proj in profile.get('projects', []):
            st.sidebar.markdown(f"- {proj.get('title')}")
            
        st.sidebar.caption("To update your profile, edit data/profile.json and refresh this page.")
        
    except Exception as e:
        st.sidebar.error(f"Error loading profile: {e}")

def render_cold_messages_tab():
    """Renders the Cold Messages tab."""
    st.markdown("### Generate Personalized Cold Outreach")
    st.markdown("Paste a job description below to generate personalized cold messages based on your projects and skills.")
    
    job_desc = st.text_area("Job Description", height=250, placeholder="Paste JD here...")
    num_vars = st.radio("Number of variations", options=[2, 3], horizontal=True)
    
    if st.button("Generate Messages", type="primary"):
        if not job_desc.strip():
            st.warning("Please paste a job description first.")
            return
            
        try:
            get_client() # Validate API Key
            with st.spinner("Analyzing JD and generating messages..."):
                result = generate_cold_messages(job_desc, num_variations=num_vars)
                
            st.success("Messages generated successfully!")
            
            for i, var in enumerate(result.get("variations", []), 1):
                angle = var.get("angle", "Unknown")
                message = var.get("message", "")
                
                st.markdown(f"**Variation {i}: {angle}**")
                st.caption(f"Word count: {len(message.split())} words")
                st.code(message, language=None)
                st.divider()
                
        except EnvironmentError as e:
            st.error(f"Configuration Error: {e}")
        except Exception as e:
            st.error(f"An error occurred: {e}")

def render_linkedin_guide_tab():
    """Renders the LinkedIn Guide tab."""
    st.markdown("### Generate LinkedIn Search & Networking Guide")
    st.markdown("Get a custom strategy on who to search for and how to reach out.")
    
    with st.expander("Optional: Add Job Description Context", expanded=True):
        job_desc = st.text_area("Job Description (Optional)", height=150, key="linkedin_jd")
        
    if st.button("Generate LinkedIn Guide", type="primary"):
        try:
            get_client() # Validate API Key
            with st.spinner("Building your networking guide..."):
                guide = generate_linkedin_guide(job_desc)
                
            st.markdown("### 🎯 Target Titles")
            for title in guide.get("target_titles", []):
                st.markdown(f"- {title}")
                
            st.markdown("### 🏢 Target Companies")
            for company in guide.get("target_companies", []):
                st.markdown(f"- {company}")
                
            st.markdown("### 🔍 Search Queries")
            for query in guide.get("search_queries", []):
                st.code(query, language=None)
                
            st.markdown("### 👥 People to Target")
            for persona in guide.get("people_to_target", []):
                with st.container():
                    st.markdown(f"**{persona.get('persona')}**")
                    st.caption(f"Why: {persona.get('why')}")
                    
                    note = persona.get('note_template', '')
                    if len(note) > 280:
                        st.warning("⚠️ Note is over 280 characters. Trim before sending on LinkedIn.")
                    else:
                        st.caption(f"{len(note)}/280 chars")
                    st.code(note, language=None)
                    st.divider()
                    
        except EnvironmentError as e:
            st.error(f"Configuration Error: {e}")
        except Exception as e:
            st.error(f"An error occurred: {e}")

def render():
    """Main render function for Module 1."""
    render_sidebar()
    
    st.title("PathFindAI — Outreach Engine")
    st.markdown("Automate the thinking behind your job search outreach.")
    st.divider()
    
    tab1, tab2 = st.tabs(["✉️ Cold Messages", "🔍 LinkedIn Guide"])
    
    with tab1:
        render_cold_messages_tab()
    with tab2:
        render_linkedin_guide_tab()

def _set_page_config():
    """Configures the Streamlit page."""
    st.set_page_config(
        page_title="PathFindAI — AI Job Search Co-Pilot",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )

if __name__ == "__main__":
    _set_page_config()
    render()
