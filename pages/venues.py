from pages import BasePage

class VenuesPage(BasePage):
    title_text    = "Venues"
    table_name    = "venue"
    pk            = "venue_id"
    search_column = "venue_name"
    columns       = ["venue_id","venue_name","venue_capacity","venue_location"]
    fields        = [
        ("Venue Name",   "venue_name"),
        ("Capacity",     "venue_capacity"),
        ("Location",     "venue_location"),
    ]