# pages/view_attendance.py
from pages import ViewPage

class ViewAttendancePage(ViewPage):
    title_text    = "Attendance Report"
    subtitle      = "Student name + Event name + Attendance status  (joins ATTENDANCE, STUDENT, EVENT)"
    view_name     = "v_attendance_report"
    search_column = "student_name"
    columns       = ["att_id","stu_id","student_name","event_name",
                     "event_date","att_status","att_timestamp"]