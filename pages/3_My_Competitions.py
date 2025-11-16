import streamlit as st
from models import CompetitionStatus, get_category_badge
from app import init_session_state

# Initialize session state
init_session_state()

def fetch_expanders(user_comps):
    for idx, comp in enumerate(user_comps):
        with st.container():
            st.write(f"{get_category_badge(comp.category, return_type='str')}\u2002**{comp.title}**")
            col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
            
            with col1:
                st.write(f"**Description:**  \n{comp.description}")

            with col2:
                st.write(f"**Time Remaining:** {comp.get_time_remaining()}")
                st.write(f"**Entry Fee:** {'Free' if comp.is_free() else f'${comp.entry_fee}'}")
            
            with col3:
                st.metric("Entries", comp.current_entries)
            
            with col4:
                total_votes = sum(entry.votes for entry in st.session_state.entries 
                                if entry.competition_id == comp.id)
                if comp.status != CompetitionStatus.OPEN:
                    st.metric("Votes", total_votes)
                else:
                    st.write("-")
        if idx < len(user_comps) - 1:
            st.markdown("---")


open_comps = [
    comp for comp in st.session_state.competitions 
    if comp.id in st.session_state.user_competitions and comp.status.value == "Open"
]
closed_comps = [
    comp for comp in st.session_state.competitions 
    if comp.id in st.session_state.user_competitions and comp.status.value == "Closed"
]
voting_comps = [
    comp for comp in st.session_state.competitions 
    if comp.id in st.session_state.user_competitions and comp.status.value == "Voting"
]

if not open_comps and not closed_comps:
    st.info("You haven't created any competitions yet.")
    if st.button("Create Your First Competition"):
        st.switch_page("pages/3_Create_Competition.py")
else:
    # OPEN COMPETITIONS
    with st.expander("Open Competitions", expanded=len(open_comps)):
        fetch_expanders(open_comps)
    
    # VOTING COMPETITIONS
    with st.expander("Voting Competitions", expanded=len(voting_comps)):
        fetch_expanders(voting_comps)

    # CLOSED COMPETITIONS
    with st.expander("Closed Competitions",  expanded=len(closed_comps)):
        fetch_expanders(closed_comps)