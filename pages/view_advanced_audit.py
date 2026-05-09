from pages import ViewPage


class ViewAdvancedAuditPage(ViewPage):
    title_text = "Advanced Audit Log"
    subtitle = "Trigger audit table showing statement-level, row-level, INSERT, UPDATE, and DELETE events"
    view_name = "advanced_audit_log"
    search_column = "trigger_name"
    columns = [
        "audit_id",
        "table_name",
        "trigger_name",
        "event_type",
        "trigger_timing",
        "trigger_level",
        "old_key",
        "new_key",
        "changed_by",
        "changed_at",
        "details",
    ]
