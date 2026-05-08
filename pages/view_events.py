# pages/view_events.py
from pages import ViewPage

class ViewEventsPage(ViewPage):
    title_text    = "Event Details"
    subtitle      = "Event name + Club name + Venue name + Date + Status  (joins EVENT, CLUB, VENUE)"
    view_name     = "v_event_details"
    search_column = "event_name"
    columns       = ["event_id","event_name","club_name","venue_name",
                     "venue_location","event_date","event_status","event_description"]