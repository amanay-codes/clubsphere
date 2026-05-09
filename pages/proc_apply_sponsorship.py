from pages import ProcedurePage


class ApplySponsorshipPage(ProcedurePage):
    title_text = "Apply Sponsorship"
    subtitle = "Calls sp_apply_sponsorship_to_budget - updates the latest budget from a sponsorship record"
    procedure_name = "sp_apply_sponsorship_to_budget"
    param_keys = ["sponsor_record_id"]
    fields = [
        ("Sponsorship Record ID", "sponsor_record_id"),
    ]
