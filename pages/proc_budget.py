from pages import ProcedurePage

class UpdateBudgetPage(ProcedurePage):
    title_text      = "Update Budget Spent"
    subtitle        = "Calls sp_update_budget_spent — adds an expense amount to the latest budget year of a club"
    procedure_name  = "sp_update_budget_spent"
    param_keys      = ["club_id", "amount"]
    fields          = [
        ("Club ID",         "club_id"),
        ("Amount to Spend", "amount"),
    ]