# pages/view_sponsorship.py
from pages import ViewPage

class ViewSponsorshipPage(ViewPage):
    title_text    = "Sponsorship Report"
    subtitle      = "Sponsor name + Club name + Amount + Date  (joins SPONSORSHIP, SPONSOR, CLUB)"
    view_name     = "v_sponsorship_report"
    search_column = "sponsor_name"
    columns       = ["sponsor_record_id","sponsor_name","sponsor_type",
                     "club_name","spons_amount","spons_date","spons_type"]