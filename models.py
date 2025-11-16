from datetime import datetime, timedelta
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional

import streamlit as st

class CompetitionStatus(Enum):
    OPEN = "Open"
    VOTING = "Voting"
    CLOSED = "Closed"

class Category(Enum):
    REMIX = "Remix"
    ORIGINAL = "Original"
    COVER = "Cover"
    INSTRUMENTAL = "Instrumental"
    OTHER = "Other"

@dataclass
class Competition:
    id: int
    title: str
    category: Category
    entry_fee: float
    max_entries: int
    current_entries: int
    start_date: datetime
    end_date: datetime
    description: str
    host: str
    status: CompetitionStatus
    
    def get_time_remaining(self) -> str:
        """Get formatted time remaining until competition ends"""
        if self.status == CompetitionStatus.CLOSED:
            return "Finished"
        
        now = datetime.now()
        if now > self.end_date:
            return "Finished"
        
        time_diff = self.end_date - now
        days = time_diff.days
        hours = time_diff.seconds // 3600
        
        if days > 0:
            return f"{days} day{'s' if days != 1 else ''}"
        elif hours > 0:
            return f"{hours} hour{'s' if hours != 1 else ''}"
        else:
            return "< 1 hour"
    
    def is_free(self) -> bool:
        """Check if competition is free"""
        return self.entry_fee == 0

@dataclass
class Entry:
    id: int
    competition_id: int
    user: str
    title: str
    link: str
    platform: str  # SoundCloud, YouTube, Bandcamp
    votes: int
    submission_date: datetime

def get_sample_competitions() -> List[Competition]:
    """Get sample competition data"""
    now = datetime.now()
    return [
        Competition(
            id=1,
            title="Lo-Fi Remix Battle",
            category=Category.REMIX,
            entry_fee=0.0,
            max_entries=50,
            current_entries=12,
            start_date=now - timedelta(days=3),
            end_date=now + timedelta(days=2),
            description="Submit your best lo-fi remix of popular tracks. Be creative with your interpretation!",
            host="user123",
            status=CompetitionStatus.OPEN
        ),
        Competition(
            id=2,
            title="Synthwave Friday",
            category=Category.ORIGINAL,
            entry_fee=3.0,
            max_entries=50,
            current_entries=24,
            start_date=now - timedelta(days=7),
            end_date=now + timedelta(days=1),
            description="Upload your best Synthwave original track. Submit a SoundCloud, YouTube, or Bandcamp link.",
            host="user456",
            status=CompetitionStatus.VOTING
        ),
        Competition(
            id=3,
            title="Jazz Solo Showdown",
            category=Category.INSTRUMENTAL,
            entry_fee=0.0,
            max_entries=30,
            current_entries=30,
            start_date=now - timedelta(days=14),
            end_date=now - timedelta(days=1),
            description="Show off your jazz improvisation skills with a solo performance.",
            host="jazzmaster",
            status=CompetitionStatus.CLOSED
        ),
        Competition(
            id=4,
            title="Electronic Dance Floor",
            category=Category.ORIGINAL,
            entry_fee=5.0,
            max_entries=100,
            current_entries=45,
            start_date=now - timedelta(days=5),
            end_date=now + timedelta(days=5),
            description="Create the next big dance floor anthem. All electronic sub-genres welcome!",
            host="dj_beat_master",
            status=CompetitionStatus.OPEN
        ),
        Competition(
            id=5,
            title="Acoustic Cover Challenge",
            category=Category.COVER,
            entry_fee=1.0,
            max_entries=25,
            current_entries=18,
            start_date=now - timedelta(days=2),
            end_date=now + timedelta(days=3),
            description="Cover any song acoustically. Showcase your arrangement and performance skills.",
            host="acoustic_vibes",
            status=CompetitionStatus.OPEN
        )
    ]

def get_sample_entries() -> List[Entry]:
    """Get sample entry data"""
    now = datetime.now()
    return [
        Entry(
            id=1,
            competition_id=2,
            user="user456",
            title="Neon Highway",
            link="https://soundcloud.com/user456/neon-highway",
            platform="SoundCloud",
            votes=15,
            submission_date=now - timedelta(days=2)
        ),
        Entry(
            id=2,
            competition_id=2,
            user="user789",
            title="Night Runner",
            link="https://youtube.com/watch?v=example",
            platform="YouTube",
            votes=12,
            submission_date=now - timedelta(days=1)
        ),
        Entry(
            id=3,
            competition_id=2,
            user="synthwave_pro",
            title="Digital Dreams",
            link="https://bandcamp.com/synthwave-pro/digital-dreams",
            platform="Bandcamp",
            votes=8,
            submission_date=now - timedelta(hours=12)
        )
    ]

def filter_competitions(competitions: List[Competition], 
                       show_free_only: bool = False,
                       show_paid_only: bool = False,
                       category_filter: Optional[str] = None,
                       sort_by: str = "newest") -> List[Competition]:
    """Filter and sort competitions based on criteria"""
    filtered = competitions.copy()
    
    # Filter by entry fee
    if show_free_only:
        filtered = [comp for comp in filtered if comp.is_free()]
    elif show_paid_only:
        filtered = [comp for comp in filtered if not comp.is_free()]
    
    # Filter by category
    if category_filter and category_filter != "All":
        filtered = [comp for comp in filtered if comp.category.value == category_filter]
    
    # Sort competitions
    if sort_by == "newest":
        filtered.sort(key=lambda x: x.start_date, reverse=True)
    elif sort_by == "ending_soon":
        filtered.sort(key=lambda x: x.end_date)
    elif sort_by == "most_entries":
        filtered.sort(key=lambda x: x.current_entries, reverse=True)
    
    return filtered

def get_category_badge(category: Category, return_type: str = "badge"):
    """Get category badge with appropriate color"""
    category_config = {
        "Remix": {"color": "violet"},
        "Original": {"color": "blue"}, 
        "Cover": {"color": "green"},
        "Instrumental": {"color": "orange"},
        "Other": {"color": "gray"}
    }
    config = category_config.get(category.value, {"color": "gray"})
    if return_type == "badge":
        st.badge(category.value, color=config["color"])
    elif return_type == "str":
        return f":{config['color']}-badge[{category.value}]"