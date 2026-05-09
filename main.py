import tkinter as tk
from tkinter import ttk, messagebox

from pages import (
    students, clubs, roles, venues, sponsors,
    events, budgets, memberships, attendance, sponsorships
)
from pages.view_membership  import ViewMembershipPage
from pages.view_events      import ViewEventsPage
from pages.view_attendance  import ViewAttendancePage
from pages.view_sponsorship import ViewSponsorshipPage
from pages.view_club_summary import ViewClubSummaryPage
from pages.view_active_directory import ViewActiveDirectoryPage
from pages.view_advanced_audit import ViewAdvancedAuditPage
from pages.view_budget_alerts import ViewBudgetAlertsPage
from pages.proc_enroll      import EnrollStudentPage
from pages.proc_attendance  import RecordAttendancePage
from pages.proc_budget      import UpdateBudgetPage
from pages.proc_apply_sponsorship import ApplySponsorshipPage
from pages.functions_dashboard import FunctionsDashboardPage
from pages.user_portal import UserPortalPage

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
    ("Club Summary View",       ViewClubSummaryPage,            "views"),
    ("Active Directory",        ViewActiveDirectoryPage,        "views"),
    ("Function Dashboard",      FunctionsDashboardPage,         "functions"),
    ("➕  Enroll Student",    EnrollStudentPage,              "procedures"),
    ("📝  Record Attendance", RecordAttendancePage,           "procedures"),
    ("💲  Update Budget",     UpdateBudgetPage,               "procedures"),
    ("Apply Sponsorship",       ApplySponsorshipPage,           "procedures"),
    ("Advanced Audit Log",      ViewAdvancedAuditPage,          "triggers"),
    ("Budget Alerts",           ViewBudgetAlertsPage,           "triggers"),
]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ClubSphere - AUI Club Management")
        self.geometry("1250x750")
        self.minsize(950, 620)
        self.configure(bg=BG)
        self._active_btn = None
        self.page_frame = None
        self._show_login()

    def _clear_window(self):
        for child in self.winfo_children():
            child.destroy()
        self._active_btn = None
        self.page_frame = None

    def _show_login(self):
        self._clear_window()
        shell = tk.Frame(self, bg=BG)
        shell.pack(fill="both", expand=True)

        header = tk.Frame(shell, bg=SIDEBAR, height=92)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="ClubSphere", bg=SIDEBAR, fg=WHITE,
                 font=("Segoe UI", 24, "bold")).pack(pady=(18, 0))
        tk.Label(header, text="Admin and Student Access", bg=SIDEBAR, fg=SUBTEXT,
                 font=("Segoe UI", 10)).pack()

        body = tk.Frame(shell, bg=BG)
        body.pack(fill="both", expand=True, padx=36, pady=34)
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=1)

        admin_card = tk.Frame(body, bg=WHITE, highlightbackground="#D0D7DE", highlightthickness=1)
        admin_card.grid(row=0, column=0, sticky="nsew", padx=(0, 16))
        tk.Label(admin_card, text="Admin Login", bg=SIDEBAR, fg=WHITE,
                 font=("Segoe UI", 15, "bold"), padx=18, pady=12).pack(fill="x")
        admin_form = tk.Frame(admin_card, bg=WHITE, padx=26, pady=24)
        admin_form.pack(fill="both", expand=True)
        self.admin_user_var = tk.StringVar()
        self.admin_pass_var = tk.StringVar()
        self._login_entry(admin_form, "Username", self.admin_user_var)
        self._login_entry(admin_form, "Password", self.admin_pass_var, show="*")
        tk.Button(admin_form, text="Open Admin View", bg=SB_SELECT, fg=WHITE,
                  font=("Segoe UI", 11, "bold"), relief="flat",
                  cursor="hand2", padx=16, pady=10,
                  command=self._login_admin).pack(fill="x", pady=(18, 0))

        user_card = tk.Frame(body, bg=WHITE, highlightbackground="#D0D7DE", highlightthickness=1)
        user_card.grid(row=0, column=1, sticky="nsew", padx=(16, 0))
        tk.Label(user_card, text="Student Login", bg=SIDEBAR, fg=WHITE,
                 font=("Segoe UI", 15, "bold"), padx=18, pady=12).pack(fill="x")
        user_form = tk.Frame(user_card, bg=WHITE, padx=26, pady=24)
        user_form.pack(fill="both", expand=True)
        self.user_email_var = tk.StringVar()
        self._login_entry(user_form, "AUI Email", self.user_email_var)
        tk.Label(user_form,
                 text="Existing students enter their email. New students can continue and complete the profile form.",
                 bg=WHITE, fg=SUBTEXT, font=("Segoe UI", 9), wraplength=420,
                 justify="left").pack(anchor="w", pady=(10, 0))
        tk.Button(user_form, text="Open Student View", bg=SIDEBAR, fg=WHITE,
                  font=("Segoe UI", 11, "bold"), relief="flat",
                  cursor="hand2", padx=16, pady=10,
                  command=self._login_user).pack(fill="x", pady=(18, 0))

    def _login_entry(self, parent, label, variable, show=None):
        tk.Label(parent, text=label, bg=WHITE, fg=SUBTEXT,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(12, 2))
        frame = tk.Frame(parent, bg="#D0D7DE", padx=1, pady=1)
        frame.pack(fill="x")
        entry = tk.Entry(frame, textvariable=variable, show=show,
                         bg=WHITE, fg="#1A1A2E", relief="flat",
                         font=("Segoe UI", 11))
        entry.pack(fill="x", ipady=8)
        return entry

    def _login_admin(self):
        if self.admin_user_var.get().strip() == "admin" and self.admin_pass_var.get() == "12345":
            self._show_admin()
        else:
            messagebox.showerror("Login Failed", "Invalid admin username or password.")

    def _login_user(self):
        email = self.user_email_var.get().strip().lower()
        if "@" not in email or "." not in email:
            messagebox.showwarning("Email Required", "Please enter a valid email address.")
            return
        self._show_user_portal(email)

    def _show_admin(self):
        self._clear_window()
        self._build_ui()
        self._show_page(0)

    def _show_user_portal(self, email):
        self._clear_window()
        self.page_frame = UserPortalPage(self, email, self._show_login)
        self.page_frame.pack(fill="both", expand=True)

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
            "functions":  "  FUNCTIONS",
            "procedures": "  ⚙   PROCEDURES",
            "triggers":   "  TRIGGERS",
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
        tk.Button(self.sidebar, text="  Logout",
                  anchor="w", bg="#DC2626", fg=WHITE,
                  activebackground="#B91C1C", activeforeground=WHITE,
                  relief="flat", bd=0,
                  font=("Segoe UI", 10, "bold"), padx=14, pady=9,
                  cursor="hand2",
                  command=self._show_login).pack(fill="x", padx=8, pady=(4, 2))

        # ── Content area ──────────────────────────────────────────
        self.content    = tk.Frame(self, bg=BG)
        self.content.pack(side="left", fill="both", expand=True)
        self.page_frame = None

    # ── Sidebar scroll handler — fixed 1 unit per tick ────────────
    def _sidebar_scroll(self, event):
        self._sb_canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

    def _scroll_treeview(self, event, tree):
        if getattr(event, "num", None) == 4:
            units = -10
        elif getattr(event, "num", None) == 5:
            units = 10
        else:
            steps = max(1, abs(event.delta) // 120)
            units = (-10 if event.delta > 0 else 10) * steps

        tree.yview_scroll(units, "units")
        return "break"

    # ── Treeview scroll — find and fix after page loads ───────────
    def _fix_treeview_scroll(self, widget):
        for child in widget.winfo_children():
            if isinstance(child, ttk.Treeview):
                child.bind("<MouseWheel>",
                    lambda e, tv=child: self._scroll_treeview(e, tv), add="")
                child.bind("<Button-4>",
                    lambda e, tv=child: self._scroll_treeview(e, tv), add="")
                child.bind("<Button-5>",
                    lambda e, tv=child: self._scroll_treeview(e, tv), add="")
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
