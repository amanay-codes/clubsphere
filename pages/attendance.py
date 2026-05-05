from pages import BasePage

class AttendancePage(BasePage):
    title_text    = "Attendance"
    table_name    = "attendance"
    pk            = "att_id"
    search_column = "stu_id"
    columns       = ["att_id","stu_id","event_id","att_status","att_timestamp"]
    fields        = [
        ("Student ID",   "stu_id"),
        ("Event ID",     "event_id"),
        ("Status",       "att_status"),
        ("Timestamp",    "att_timestamp"),
    ]
    dropdowns     = {
        "att_status": ["Present", "Absent", "Excused"]
    }