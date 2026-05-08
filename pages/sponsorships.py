from pages import BasePage


class SponsorshipsPage(BasePage):
    title_text = "Sponsorships"
    table_name = "sponsorship"
    pk = "sponsor_record_id"
    search_column = "club_id"
    columns = [
        "sponsor_record_id",
        "sponsor_id",
        "club_id",
        "spons_amount",
        "spons_date",
        "spons_type",
    ]
    fields = [
        ("Sponsor ID", "sponsor_id"),
        ("Club ID", "club_id"),
        ("Amount", "spons_amount"),
        ("Date", "spons_date"),
        ("Type", "spons_type"),
    ]
