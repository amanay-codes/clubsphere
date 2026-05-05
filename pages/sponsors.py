from pages import BasePage

class SponsorsPage(BasePage):
    title_text    = "Sponsors"
    table_name    = "sponsor"
    pk            = "sponsor_id"
    search_column = "sponsor_name"
    columns       = ["sponsor_id","sponsor_name","sponsor_type","sponsor_email","sponsor_phone"]
    fields        = [
        ("Name",         "sponsor_name"),
        ("Type",         "sponsor_type"),
        ("Email",        "sponsor_email"),
        ("Phone",        "sponsor_phone"),
    ]
    dropdowns     = {
        "sponsor_type": ["Corporate", "Individual", "Institutional"]
    }