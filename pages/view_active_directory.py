from pages import ViewPage


class ViewActiveDirectoryPage(ViewPage):
    title_text = "Active Student Directory"
    subtitle = "Security view: only active members and selected student columns are exposed"
    view_name = "v_active_student_directory"
    search_column = "student_name"
    columns = ["stu_id", "student_name", "stu_email", "stu_major"]
