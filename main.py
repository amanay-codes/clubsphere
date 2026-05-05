import tkinter as tk
from tkinter import ttk, font
from pages import (
    students, clubs, roles, venues, sponsors,
    events, budgets, memberships, attendance, sponsorships
)

# ── colour palette ──────────────────────────────────────────────────
BG        = "#F4F6F9"
SIDEBAR   = "#1A4731"
SB_HOVER  = "#2E7D4F"
SB_SELECT = "#4CAF6F"
WHITE     = "#FFFFFF"
TEXT      = "#222222"
HEADER    = "#1A4731"

PAGES = [
    ("Students",     students.StudentsPage),
    ("Clubs",        clubs.ClubsPage),
    ("Roles",        roles.RolesPage),
    ("Venues",       venues.VenuesPage),
    ("Sponsors",     sponsors.SponsorsPage),
    ("Events",       events.EventsPage),
    ("Budgets",      budgets.BudgetsPage),
    ("Memberships",  memberships.MembershipsPage),
    ("Attendance",   attendance.AttendancePage),
    ("Sponsorships", sponsorships.SponsorshipsPage),
]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ClubSphere — AUI Club Management")
        self.geometry("1100x650")
        self.resizable(True, True)
        self.configure(bg=BG)

        self._build_ui()
        self._show_page(0)

    # ── layout ──────────────────────────────────────────────────────
    def _build_ui(self):
        # Sidebar
        self.sidebar = tk.Frame(self, bg=SIDEBAR, width=200)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar, text="ClubSphere",
            bg=SIDEBAR, fg=WHITE,
            font=("Helvetica", 16, "bold"), pady=20
        ).pack(fill="x")

        tk.Label(
            self.sidebar, text="AUI Club Management",
            bg=SIDEBAR, fg="#A5D6A7",
            font=("Helvetica", 9), pady=2
        ).pack(fill="x")

        ttk.Separator(self.sidebar, orient="horizontal").pack(fill="x", pady=10)

        # Nav buttons
        self.nav_buttons = []
        for i, (name, _) in enumerate(PAGES):
            btn = tk.Button(
                self.sidebar, text=f"  {name}",
                anchor="w", bg=SIDEBAR, fg=WHITE,
                activebackground=SB_HOVER, activeforeground=WHITE,
                relief="flat", bd=0,
                font=("Helvetica", 11), padx=10, pady=8,
                cursor="hand2",
                command=lambda idx=i: self._show_page(idx)
            )
            btn.pack(fill="x")
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=SB_HOVER) if b != self._active_btn else None)
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=SIDEBAR) if b != self._active_btn else None)
            self.nav_buttons.append(btn)

        self._active_btn = None

        # Main content area
        self.content = tk.Frame(self, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)

        # Current page frame holder
        self.page_frame = None

    # ── navigation ──────────────────────────────────────────────────
    def _show_page(self, index):
        # Reset all buttons
        for btn in self.nav_buttons:
            btn.config(bg=SIDEBAR)

        # Highlight selected
        self.nav_buttons[index].config(bg=SB_SELECT)
        self._active_btn = self.nav_buttons[index]

        # Destroy current page
        if self.page_frame:
            self.page_frame.destroy()

        # Load new page
        _, PageClass = PAGES[index]
        self.page_frame = PageClass(self.content)
        self.page_frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()