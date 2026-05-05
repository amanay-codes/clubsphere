from pages import BasePage

class RolesPage(BasePage):
    title_text    = "Roles"
    table_name    = "role"
    pk            = "role_id"
    search_column = "role_name"
    columns       = ["role_id","role_name","role_description"]
    fields        = [
        ("Role Name",    "role_name"),
        ("Description",  "role_description"),
    ]