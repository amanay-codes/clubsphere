# pages/view_membership.py
from pages import ViewPage

class ViewMembershipPage(ViewPage):
    title_text    = "Membership Details"
    subtitle      = "Student name + Club name + Role name + Status  (joins MEMBERSHIP, STUDENT, CLUB, ROLE)"
    view_name     = "v_membership_details"
    search_column = "student_name"
    columns       = ["memb_id","stu_id","student_name","stu_email",
                     "club_id","club_name","role_name","memb_join_date","memb_status"]