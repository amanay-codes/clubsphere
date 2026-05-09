from pages import ViewPage


class ViewBudgetAlertsPage(ViewPage):
    title_text = "Budget Alerts"
    subtitle = "AFTER UPDATE trigger output when budget status changes to WATCH or OVER"
    view_name = "budget_alert"
    search_column = "club_id"
    columns = [
        "alert_id",
        "club_id",
        "budget_year",
        "alert_message",
        "created_at",
        "resolved",
    ]
