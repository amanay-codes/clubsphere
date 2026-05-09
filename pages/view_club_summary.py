from pages import ViewPage


class ViewClubSummaryPage(ViewPage):
    title_text = "Club Activity Summary"
    subtitle = "Aggregate view with computed columns: members, events, sponsorships, and remaining budget"
    view_name = "v_club_activity_summary"
    search_column = "club_name"
    columns = [
        "club_id",
        "club_name",
        "active_members",
        "total_events",
        "total_sponsorship",
        "latest_budget_allocated",
        "latest_budget_spent",
        "budget_remaining",
    ]
