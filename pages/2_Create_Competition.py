import streamlit as st
from datetime import datetime, timedelta

from models import (
    Competition, CompetitionStatus, Category, get_category_badge
)
from app import init_session_state

# Initialize session state
init_session_state()

# Page content
st.title("Create a New Competition")

with st.form("create_competition"):
    # Basic info
    title = st.text_input("Title*", placeholder="Enter competition title")
    
    col1, col2 = st.columns(2)
    
    with col1:
        category = st.selectbox("Category*", [cat.value for cat in Category])
        entry_fee = st.selectbox("Entry Fee", [0, 1, 3, 5], 
                               format_func=lambda x: "Free" if x == 0 else f"${x}")
    
    with col2:
        max_entries = st.selectbox("Max Entries", [10, 25, 50, 100])
        duration_days = st.number_input("Duration (days)", min_value=1, max_value=30, value=7)
    
    # Dates
    st.subheader("Schedule")
    col1, col2 = st.columns(2)
    
    with col1:
        start_date = st.date_input("Start Date", value=datetime.now().date())
    
    with col2:
        end_date = st.date_input("End Date", 
                               value=(datetime.now() + timedelta(days=duration_days)).date())
    
    # Description
    description = st.text_area("Description*", 
                             placeholder="Describe your competition rules, requirements, and judging criteria",
                             height=150)
    
    # Submit button
    submitted = st.form_submit_button("Create Competition", type="primary")
    
    if submitted:
        if not title or not description:
            st.error("Please fill in all required fields (marked with *)")
        elif start_date >= end_date:
            st.error("End date must be after start date")
        else:
            # Create new competition
            new_id = max(comp.id for comp in st.session_state.competitions) + 1
            new_competition = Competition(
                id=new_id,
                title=title,
                category=Category(category),
                entry_fee=float(entry_fee),
                max_entries=max_entries,
                current_entries=0,
                start_date=datetime.combine(start_date, datetime.min.time()),
                end_date=datetime.combine(end_date, datetime.max.time()),
                description=description,
                host="current_user",  # In a real app, this would be the logged-in user
                status=CompetitionStatus.OPEN
            )
            
            st.session_state.competitions.append(new_competition)
            st.session_state.user_competitions.append(new_id)
            
            st.success(f"Competition '{title}' created successfully!")
            st.balloons()