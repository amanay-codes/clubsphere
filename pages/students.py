from pages import BasePage

class StudentsPage(BasePage):
    title_text    = "Students"
    table_name    = "student"
    pk            = "stu_id"
    search_column = "stu_id"
    columns       = ["stu_id","stu_fname","stu_lname","stu_email","stu_major","stu_year","stu_phone"]
    fields        = [
        ("Student ID",   "stu_id"),
        ("First Name",   "stu_fname"),
        ("Last Name",    "stu_lname"),
        ("Email",        "stu_email"),
        ("Major",        "stu_major"),
        ("Year",         "stu_year"),
        ("Phone",        "stu_phone"),
    ]