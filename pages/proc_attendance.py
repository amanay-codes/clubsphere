from pages import ProcedurePage

class RecordAttendancePage(ProcedurePage):
    title_text      = "Record Attendance"
    subtitle        = "Calls sp_record_attendance — inserts an attendance record with the current timestamp"
    procedure_name  = "sp_record_attendance"
    param_keys      = ["stu_id", "event_id", "att_status"]
    fields          = [
        ("Student ID",  "stu_id"),
        ("Event ID",    "event_id"),
        ("Status",      "att_status"),
    ]
    dropdowns       = {
        "att_status": ["Present", "Absent", "Excused"]
    }