import streamlit as st
from models import CompetitionStatus, Category, filter_competitions, get_category_badge
from app import init_session_state

# Initialize session state
init_session_state()

# Page content
st.title("Explore active competitions")

# Competition Details Dialog
@st.dialog("Competition Details", width="medium")
def show_competition_details(comp):
    """Show competition details in a dialog"""
    st.subheader(comp.title)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Description:**")
        st.write(comp.description)
        
        st.markdown("**Category:**")
        get_category_badge(comp.category)
        
        st.markdown("**Entry Fee:**")
        st.write("Free" if comp.is_free() else f"${comp.entry_fee}")
    
    with col2:
        st.markdown("**Status:**")
        status_indicator = {
            CompetitionStatus.OPEN: "🟢 Open",
            CompetitionStatus.VOTING: "🗳️ Voting", 
            CompetitionStatus.CLOSED: "🔒 Closed"
        }
        st.write(status_indicator.get(comp.status, comp.status.value))
        
        st.markdown("**Time Remaining:**")
        st.write(comp.get_time_remaining())
        
        st.markdown("**Entries:**")
        st.write(f"{comp.current_entries}/{comp.max_entries}")
    
    st.markdown("---")
    
    # Entry submission section
    if comp.status == CompetitionStatus.OPEN:
        st.markdown("### Submit Your Entry")
        
        with st.form("entry_form"):
            entry_title = st.text_input("Entry Title")
            entry_description = st.text_area("Description")
            audio_file = st.file_uploader("Upload Audio File", type=['mp3', 'wav', 'flac'])
            
            submitted = st.form_submit_button("Submit Entry")
            
            if submitted and entry_title and entry_description:
                st.success(f"Entry '{entry_title}' submitted successfully!")
                st.rerun()
    
    elif comp.status == CompetitionStatus.VOTING:
        st.markdown("### Voting Phase")
        st.info("Entries are now in the voting phase. Check back for results!")
    
    else:
        st.markdown("### Competition Closed")
        st.warning("This competition has ended.")

# Filters
col1, col2, col3 = st.columns(3)

with col1:
    filter_type = st.radio("Entry Fee", ["All", "Free", "Paid"], horizontal=True)

with col2:
    categories = ["All"] + [cat.value for cat in Category]
    selected_category = st.selectbox("Select Category", categories)

with col3:
    sort_options = ["newest", "ending_soon", "most_entries"]
    sort_labels = ["Newest", "Ending Soon", "Most Entries"]
    sort_by = st.selectbox("Sort", 
                          options=sort_options,
                          format_func=lambda x: sort_labels[sort_options.index(x)])

# Apply filters
show_free = filter_type == "Free"
show_paid = filter_type == "Paid"
category_filter = selected_category if selected_category != "All" else None

filtered_competitions = filter_competitions(
    st.session_state.competitions,
    show_free_only=show_free,
    show_paid_only=show_paid,
    category_filter=category_filter,
    sort_by=sort_by
)

# Search
search_term = st.text_input("Search Competitions", placeholder="Enter competition title or description...")

if search_term:
    filtered_competitions = [
        comp for comp in filtered_competitions
        if (search_term.lower() in comp.title.lower() or 
            search_term.lower() in comp.description.lower() or
            search_term.lower() in comp.category.value.lower())
    ]

# Display competitions table
st.markdown("---")

if not filtered_competitions:
    st.info("No competitions found matching your criteria.")
else:
    # Display with clickable rows that open dialog
    for idx, comp in enumerate(filtered_competitions):
        with st.container():
            col1, col2, col3, col4, col5, col6 = st.columns([3, 1.5, 1, 1, 1, 1])
            
            with col1:
                if st.button(comp.title, key=f"comp_{comp.id}", use_container_width=True):
                    show_competition_details(comp)
            
            with col2:
                get_category_badge(comp.category)
            
            with col3:
                st.write("Free" if comp.is_free() else f"${comp.entry_fee}")
            
            with col4:
                status_indicator = {
                    CompetitionStatus.OPEN: "🟢 Open",
                    CompetitionStatus.VOTING: "🗳️ Voting", 
                    CompetitionStatus.CLOSED: "🔒 Closed"
                }
                st.write(status_indicator.get(comp.status, comp.status.value))
            
            with col5:
                st.write(comp.get_time_remaining())
            
            with col6:
                st.write(f"{comp.current_entries}/{comp.max_entries}")
        
        if idx < len(filtered_competitions) - 1:
            st.divider()