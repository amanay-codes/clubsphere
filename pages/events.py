from pages import BasePage

class EventsPage(BasePage):
    title_text    = "Events"
    table_name    = "event"
    pk            = "event_id"
    search_column = "event_name"
    columns       = ["event_id","club_id","venue_id","event_name","event_date","event_status","event_description"]
    fields        = [
        ("Club ID",      "club_id"),
        ("Venue ID",     "venue_id"),
        ("Event Name",   "event_name"),
        ("Date",         "event_date"),
        ("Status",       "event_status"),
        ("Description",  "event_description"),
    ]
    dropdowns     = {
        "event_status": ["Planned", "Ongoing", "Completed", "Cancelled"]
    }