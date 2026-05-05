from pages import BasePage

class MembershipsPage(BasePage):
    title_text    = "Memberships"
    table_name    = "membership"
    pk            = "memb_id"
    search_column = "stu_id"
    columns       = ["memb_id","stu_id","club_id","role_id","memb_join_date","memb_status"]
    fields        = [
        ("Student ID",   "stu_id"),
        ("Club ID",      "club_id"),
        ("Role ID",      "role_id"),
        ("Join Date",    "memb_join_date"),
        ("Status",       "memb_status"),
    ]
    dropdowns     = {
        "memb_status": ["Active", "Inactive", "Suspended"]
    }