from pages import BasePage

class BudgetsPage(BasePage):
    title_text    = "Budgets"
    table_name    = "budget"
    pk            = "budget_id"
    search_column = "club_id"
    # computed column shown in the table
    columns       = ["budget_id","club_id","budget_year","budget_allocated","budget_spent","budget_status","budget_remaining"]
    select_query  = """
        SELECT budget_id, club_id, budget_year, budget_allocated, budget_spent,
               budget_status,
               (budget_allocated - budget_spent) AS budget_remaining
        FROM budget
    """
    fields        = [
        ("Club ID",          "club_id"),
        ("Year",             "budget_year"),
        ("Allocated",        "budget_allocated"),
        ("Spent",            "budget_spent"),
    ]
