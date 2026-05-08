from pages import ProcedurePage

class EnrollStudentPage(ProcedurePage):
    title_text      = "Enroll Student"
    subtitle        = "Calls sp_enroll_student — inserts a new membership with today's date and Active status"
    procedure_name  = "sp_enroll_student"
    param_keys      = ["stu_id", "club_id", "role_id"]
    fields          = [
        ("Student ID",  "stu_id"),
        ("Club ID",     "club_id"),
        ("Role ID",     "role_id"),
    ]