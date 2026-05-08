import tkinter as tk
from tkinter import ttk

from pages import (
    students, clubs, roles, venues, sponsors,
    events, budgets, memberships, attendance, sponsorships
)
from pages.view_membership  import ViewMembershipPage
from pages.view_events      import ViewEventsPage
from pages.view_attendance  import ViewAttendancePage
from pages.view_sponsorship import ViewSponsorshipPage
from pages.proc_enroll      import EnrollStudentPage
from pages.proc_attendance  import RecordAttendancePage
from pages.proc_budget      import UpdateBudgetPage

# ── Full blue palette ─────────────────────────────────────────────
BG        = "#F0F4F8"
SIDEBAR   = "#1A2A4A"
SB_HOVER  = "#2E4170"
SB_SELECT = "#3B5BDB"
WHITE     = "#FFFFFF"
SUBTEXT   = "#A0AEC0"
SECTION   = "#7B9ED9"

PAGES = [
    ("🎓  Students",          students.StudentsPage,          "tables"),
    ("🏛  Clubs",             clubs.ClubsPage,                "tables"),
    ("🎭  Roles",             roles.RolesPage,                "tables"),
    ("📍  Venues",            venues.VenuesPage,              "tables"),
    ("💼  Sponsors",          sponsors.SponsorsPage,          "tables"),
    ("📅  Events",            events.EventsPage,              "tables"),
    ("💰  Budgets",           budgets.BudgetsPage,            "tables"),
    ("🤝  Memberships",       memberships.MembershipsPage,    "tables"),
    ("✅  Attendance",        attendance.AttendancePage,      "tables"),
    ("🤑  Sponsorships",      sponsorships.SponsorshipsPage,  "tables"),
    ("👥  Membership View",   ViewMembershipPage,             "views"),
    ("🗓  Event View",        ViewEventsPage,                 "views"),
    ("📊  Attendance View",   ViewAttendancePage,             "views"),
    ("💸  Sponsorship View",  ViewSponsorshipPage,            "views"),
    ("➕  Enroll Student",    EnrollStudentPage,              "procedures"),
    ("📝  Record Attendance", RecordAttendancePage,           "procedures"),
    ("💲  Update Budget",     UpdateBudgetPage,               "procedures"),
]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ClubSphere - AUI Club Management")
        self.geometry("1250x750")
        self.minsize(950, 620)
        self.configure(bg=BG)
        self._active_btn = None
        self._build_ui()
        self._show_page(0)

    def _build_ui(self):
        # ── Sidebar ───────────────────────────────────────────────
        sidebar_outer = tk.Frame(self, bg=SIDEBAR, width=230)
        sidebar_outer.pack(side="left", fill="y")
        sidebar_outer.pack_propagate(False)

        self._sb_canvas = tk.Canvas(
            sidebar_outer, bg=SIDEBAR,
            highlightthickness=0, width=230
        )
        self._sb_canvas.pack(side="left", fill="both", expand=True)

        self.sidebar = tk.Frame(self._sb_canvas, bg=SIDEBAR)
        self._sb_win  = self._sb_canvas.create_window(
            (0, 0), window=self.sidebar, anchor="nw")

        self.sidebar.bind("<Configure>", lambda e: self._sb_canvas.configure(
            scrollregion=self._sb_canvas.bbox("all")))

        # Sidebar scroll — controlled speed (1 unit per tick)
        self._sb_canvas.bind("<MouseWheel>", self._sidebar_scroll)
        self.sidebar.bind(  "<MouseWheel>", self._sidebar_scroll)

        # Logo
        logo = tk.Frame(self.sidebar, bg=SIDEBAR, pady=22)
        logo.pack(fill="x")
        logo.bind("<MouseWheel>", self._sidebar_scroll)
        tk.Label(logo, text="ClubSphere", bg=SIDEBAR, fg=WHITE,
                 font=("Segoe UI", 17, "bold")).pack()
        tk.Label(logo, text="AUI Club Management", bg=SIDEBAR, fg=SUBTEXT,
                 font=("Segoe UI", 9)).pack()

        tk.Frame(self.sidebar, bg="#2E4170", height=1).pack(
            fill="x", padx=16, pady=2)

        # Nav buttons
        self.nav_buttons   = []
        current_section    = None
        section_labels     = {
            "tables":     "  📋  TABLES",
            "views":      "  🔍  VIEWS",
            "procedures": "  ⚙   PROCEDURES",
        }

        for i, (name, cls, section) in enumerate(PAGES):
            if section != current_section:
                current_section = section
                sep = tk.Frame(self.sidebar, bg="#2E4170", height=1)
                sep.pack(fill="x", padx=16, pady=(12, 4))
                sep.bind("<MouseWheel>", self._sidebar_scroll)
                lbl = tk.Label(self.sidebar,
                               text=section_labels[section],
                               bg=SIDEBAR, fg=SECTION,
                               font=("Segoe UI", 8, "bold"), anchor="w")
                lbl.pack(fill="x", pady=(0, 4), padx=8)
                lbl.bind("<MouseWheel>", self._sidebar_scroll)

            btn = tk.Button(
                self.sidebar, text=f"  {name}",
                anchor="w", bg=SIDEBAR, fg=WHITE,
                activebackground=SB_HOVER, activeforeground=WHITE,
                relief="flat", bd=0,
                font=("Segoe UI", 10), padx=14, pady=9,
                cursor="hand2",
                command=lambda idx=i: self._show_page(idx)
            )
            btn.pack(fill="x", padx=8, pady=1)
            btn.bind("<Enter>",
                lambda e, b=btn: b.config(bg=SB_HOVER)
                if b != self._active_btn else None)
            btn.bind("<Leave>",
                lambda e, b=btn: b.config(bg=SIDEBAR)
                if b != self._active_btn else None)
            btn.bind("<MouseWheel>", self._sidebar_scroll)
            self.nav_buttons.append(btn)

        # Footer
        tk.Frame(self.sidebar, bg="#2E4170", height=1).pack(
            fill="x", padx=16, pady=(16, 4))
        tk.Label(self.sidebar, text="CSC 3326 — Spring 2026",
                 bg=SIDEBAR, fg=SECTION,
                 font=("Segoe UI", 8), pady=10).pack()

        # ── Content area ──────────────────────────────────────────
        self.content    = tk.Frame(self, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)
        self.page_frame = None

    # ── Sidebar scroll handler — fixed 1 unit per tick ────────────
    def _sidebar_scroll(self, event):
        self._sb_canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

    # ── Treeview scroll — find and fix after page loads ───────────
    def _fix_treeview_scroll(self, widget):
        for child in widget.winfo_children():
            if isinstance(child, ttk.Treeview):
                child.bind("<MouseWheel>",
                    lambda e, tv=child: tv.yview_scroll(
                        -3 if e.delta > 0 else 3, "units"), add="")
            else:
                self._fix_treeview_scroll(child)

    def _show_page(self, index):
        for btn in self.nav_buttons:
            btn.config(bg=SIDEBAR, font=("Segoe UI", 10))
        self.nav_buttons[index].config(bg=SB_SELECT,
                                       font=("Segoe UI", 10, "bold"))
        self._active_btn = self.nav_buttons[index]

        if self.page_frame:
            self.page_frame.destroy()

        _, PageClass, _ = PAGES[index]
        self.page_frame = PageClass(self.content)
        self.page_frame.pack(fill="both", expand=True)

        # Fix treeview scroll speed after widgets are rendered
        self.after(150, lambda: self._fix_treeview_scroll(self.page_frame))


if __name__ == "__main__":
    app = App()
    app.mainloop()