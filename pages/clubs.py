from pages import BasePage

class ClubsPage(BasePage):
    title_text    = "Clubs"
    table_name    = "club"
    pk            = "club_id"
    search_column = "club_name"
    columns       = ["club_id","club_name","club_category","club_found_date","club_description"]
    fields        = [
        ("Club ID",      "club_id"),
        ("Name",         "club_name"),
        ("Category",     "club_category"),
        ("Founded Date", "club_found_date"),
        ("Description",  "club_description"),
    ]