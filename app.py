import streamlit as st
from models import get_sample_competitions, get_sample_entries

def init_session_state():
    """Initialize session state variables"""
    if 'competitions' not in st.session_state:
        st.session_state.competitions = get_sample_competitions()
    
    if 'entries' not in st.session_state:
        st.session_state.entries = get_sample_entries()
    
    if 'selected_competition' not in st.session_state:
        st.session_state.selected_competition = None
    
    if 'user_competitions' not in st.session_state:
        # Sample user competitions for "My Competitions" page
        st.session_state.user_competitions = [1, 3]  # Competition IDs

def main():
    """Main application function"""
    st.set_page_config(
        page_title="Music Competition Hub",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Initialize session state
    init_session_state()
    
    # Define navigation pages
    pages = {
        "Main": [
            st.Page("pages/1_Active_Competitions.py", title="Active Competitions"),
        ],
        "Manage": [
            st.Page("pages/2_Create_Competition.py", title="Create Competition"),
            st.Page("pages/3_My_Competitions.py", title="My Competitions"),
        ]
    }
    
    # Create navigation
    pg = st.navigation(pages, position="top")
    pg.run()

if __name__ == "__main__":
    main()