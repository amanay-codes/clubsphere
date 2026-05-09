import tkinter as tk
from tkinter import ttk, messagebox

from database.connection import get_connection
from pages import BG, WHITE, DARK_BLUE, MID_BLUE, ACCENT, LIGHT_BLUE, BORDER, TEXT, SUBTEXT, RED


class UserPortalPage(tk.Frame):
    def __init__(self, parent, email, on_logout):
        super().__init__(parent, bg=BG)
        self.email = email.strip().lower()
        self.on_logout = on_logout
        self.conn = get_connection()
        self.cursor = self.conn.cursor()
        self.student = None
        self.profile_entries = {}
        self._load_student()
        self._build()
        self._fill_profile()
        self.load_clubs()
        self.load_memberships()

    def _load_student(self):
        self.cursor.execute(
            """
            SELECT stu_id, stu_fname, stu_lname, stu_email, stu_major, stu_year, stu_phone
            FROM student
            WHERE lower(stu_email) = %s
            """,
            (self.email,),
        )
        self.student = self.cursor.fetchone()

    def _build(self):
        header = tk.Frame(self, bg=DARK_BLUE, height=68)
        header.pack(fill="x")
        header.pack_propagate(False)
        title = "Student Portal"
        if self.student:
            title = f"Student Portal - {self.student[1]} {self.student[2]}"
        tk.Label(header, text=title, bg=DARK_BLUE, fg=WHITE,
                 font=("Segoe UI", 20, "bold"), padx=24).pack(side="left", pady=14)
        tk.Label(header, text=self.email, bg=MID_BLUE, fg=WHITE,
                 font=("Segoe UI", 9, "bold"), padx=10, pady=4).pack(side="left", pady=22)
        tk.Button(header, text="Logout", bg=RED, fg=WHITE,
                  font=("Segoe UI", 10, "bold"), relief="flat",
                  cursor="hand2", padx=16, pady=8,
                  command=self.on_logout).pack(side="right", padx=24, pady=14)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=22, pady=18)
        body.columnconfigure(0, weight=0)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        self._build_profile_card(body)
        self._build_tables(body)

    def _build_profile_card(self, parent):
        card = tk.Frame(parent, bg=WHITE, highlightbackground=BORDER, highlightthickness=1)
        card.grid(row=0, column=0, sticky="ns", padx=(0, 18))

        tk.Label(card, text="Profile", bg=DARK_BLUE, fg=WHITE,
                 font=("Segoe UI", 12, "bold"), padx=18, pady=10).pack(fill="x")

        form = tk.Frame(card, bg=WHITE, padx=18, pady=16)
        form.pack(fill="x")

        fields = [
            ("Student ID", "stu_id"),
            ("First Name", "stu_fname"),
            ("Last Name", "stu_lname"),
            ("Email", "stu_email"),
            ("Major", "stu_major"),
            ("Year", "stu_year"),
            ("Phone", "stu_phone"),
        ]
        for label, key in fields:
            tk.Label(form, text=label, bg=WHITE, fg=SUBTEXT,
                     font=("Segoe UI", 9)).pack(anchor="w", pady=(8, 1))
            box = tk.Frame(form, bg=BORDER, padx=1, pady=1)
            box.pack(fill="x")
            ent = tk.Entry(box, bg=WHITE, fg=TEXT, relief="flat",
                           font=("Segoe UI", 10), width=28)
            ent.pack(fill="x", ipady=6)
            self.profile_entries[key] = ent

        self.profile_entries["stu_email"].insert(0, self.email)

        hint = "Existing users can update their info. New emails create a student profile first."
        tk.Label(form, text=hint, bg=WHITE, fg=SUBTEXT, wraplength=240,
                 justify="left", font=("Segoe UI", 8)).pack(anchor="w", pady=(12, 4))

        tk.Button(form, text="Save Profile", bg=ACCENT, fg=WHITE,
                  font=("Segoe UI", 10, "bold"), relief="flat",
                  cursor="hand2", padx=16, pady=8,
                  command=self.save_profile).pack(fill="x", pady=(8, 0))

    def _build_tables(self, parent):
        area = tk.Frame(parent, bg=BG)
        area.grid(row=0, column=1, sticky="nsew")
        area.rowconfigure(0, weight=1)
        area.rowconfigure(1, weight=1)
        area.columnconfigure(0, weight=1)

        clubs_card = self._table_card(area, "Available Clubs", 0)
        self.clubs_tree = self._make_tree(
            clubs_card,
            ["club_id", "club_name", "club_category", "active_members", "club_description"],
            [90, 190, 120, 110, 320],
        )
        buttons = tk.Frame(clubs_card, bg=WHITE, padx=14, pady=10)
        buttons.pack(fill="x")
        tk.Button(buttons, text="Join Selected Club", bg=DARK_BLUE, fg=WHITE,
                  font=("Segoe UI", 10, "bold"), relief="flat",
                  cursor="hand2", padx=16, pady=8,
                  command=self.join_selected_club).pack(side="left")
        tk.Button(buttons, text="Refresh", bg="#6B7280", fg=WHITE,
                  font=("Segoe UI", 10), relief="flat",
                  cursor="hand2", padx=14, pady=8,
                  command=self.refresh_all).pack(side="left", padx=8)

        memberships_card = self._table_card(area, "My Memberships", 1)
        self.memberships_tree = self._make_tree(
            memberships_card,
            ["memb_id", "club_name", "role_name", "memb_join_date", "memb_status"],
            [90, 220, 140, 140, 120],
        )
        actions = tk.Frame(memberships_card, bg=WHITE, padx=14, pady=10)
        actions.pack(fill="x")
        tk.Button(actions, text="Leave Selected Club", bg=RED, fg=WHITE,
                  font=("Segoe UI", 10, "bold"), relief="flat",
                  cursor="hand2", padx=16, pady=8,
                  command=self.leave_selected_club).pack(side="left")

    def _table_card(self, parent, title, row):
        card = tk.Frame(parent, bg=WHITE, highlightbackground=BORDER, highlightthickness=1)
        card.grid(row=row, column=0, sticky="nsew", pady=(0, 16) if row == 0 else 0)
        tk.Label(card, text=title, bg=WHITE, fg=DARK_BLUE,
                 font=("Segoe UI", 13, "bold"), padx=14, pady=10).pack(anchor="w")
        return card

    def _make_tree(self, parent, columns, widths):
        frame = tk.Frame(parent, bg=WHITE)
        frame.pack(fill="both", expand=True)
        tree = ttk.Treeview(frame, columns=columns, show="headings", selectmode="browse")
        for col, width in zip(columns, widths):
            tree.heading(col, text=col.upper())
            tree.column(col, width=width, anchor="center", minwidth=70)
        vsb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")
        tree.pack(fill="both", expand=True)
        return tree

    def _fill_profile(self):
        if not self.student:
            self._generate_student_id()
            return
        keys = ["stu_id", "stu_fname", "stu_lname", "stu_email", "stu_major", "stu_year", "stu_phone"]
        for key, value in zip(keys, self.student):
            entry = self.profile_entries[key]
            entry.delete(0, tk.END)
            entry.insert(0, "" if value is None else str(value))
        self.profile_entries["stu_id"].config(state="disabled")
        self.profile_entries["stu_email"].config(state="disabled")

    def _generate_student_id(self):
        self.cursor.execute(
            """
            SELECT COALESCE(MAX(CAST(SUBSTRING(stu_id FROM 2) AS INT)), 0) + 1
            FROM student
            WHERE stu_id ~ '^S[0-9]+$'
            """
        )
        next_id = self.cursor.fetchone()[0]
        self.profile_entries["stu_id"].delete(0, tk.END)
        self.profile_entries["stu_id"].insert(0, f"S{next_id:03d}")

    def _profile_values(self):
        return {
            key: entry.get().strip()
            for key, entry in self.profile_entries.items()
        }

    def save_profile(self):
        data = self._profile_values()
        required = ["stu_id", "stu_fname", "stu_lname", "stu_email"]
        if any(not data[key] for key in required):
            messagebox.showwarning("Missing Info", "Student ID, first name, last name, and email are required.")
            return
        try:
            year = int(data["stu_year"]) if data["stu_year"] else None
            if self.student:
                self.cursor.execute(
                    """
                    UPDATE student
                    SET stu_fname = %s, stu_lname = %s, stu_major = %s,
                        stu_year = %s, stu_phone = %s
                    WHERE stu_id = %s
                    """,
                    (data["stu_fname"], data["stu_lname"], data["stu_major"],
                     year, data["stu_phone"], self.student[0]),
                )
            else:
                self.cursor.execute(
                    """
                    INSERT INTO student (stu_id, stu_fname, stu_lname, stu_email, stu_major, stu_year, stu_phone)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (data["stu_id"], data["stu_fname"], data["stu_lname"], data["stu_email"],
                     data["stu_major"], year, data["stu_phone"]),
                )
            self.conn.commit()
            self.email = data["stu_email"].lower()
            self._load_student()
            self._fill_profile()
            self.refresh_all()
            messagebox.showinfo("Saved", "Your profile was saved.")
        except Exception as e:
            self.conn.rollback()
            messagebox.showerror("Profile Error", str(e))

    def refresh_all(self):
        self.load_clubs()
        self.load_memberships()

    def load_clubs(self):
        for row in self.clubs_tree.get_children():
            self.clubs_tree.delete(row)
        self.cursor.execute(
            """
            SELECT c.club_id, c.club_name, c.club_category,
                   fn_count_club_members(c.club_id) AS active_members,
                   c.club_description
            FROM club c
            ORDER BY c.club_name
            """
        )
        for row in self.cursor.fetchall():
            self.clubs_tree.insert("", "end", values=row)

    def load_memberships(self):
        for row in self.memberships_tree.get_children():
            self.memberships_tree.delete(row)
        if not self.student:
            return
        self.cursor.execute(
            """
            SELECT m.memb_id, c.club_name, r.role_name, m.memb_join_date, m.memb_status
            FROM membership m
            JOIN club c ON c.club_id = m.club_id
            JOIN role r ON r.role_id = m.role_id
            WHERE m.stu_id = %s
            ORDER BY m.memb_join_date DESC, c.club_name
            """,
            (self.student[0],),
        )
        for row in self.cursor.fetchall():
            self.memberships_tree.insert("", "end", values=row)

    def _member_role_id(self):
        self.cursor.execute("SELECT role_id FROM role WHERE lower(role_name) = 'member' LIMIT 1")
        row = self.cursor.fetchone()
        if row:
            return row[0]
        self.cursor.execute(
            "INSERT INTO role (role_name, role_description) VALUES ('Member', 'Regular club member') RETURNING role_id"
        )
        return self.cursor.fetchone()[0]

    def join_selected_club(self):
        if not self.student:
            messagebox.showwarning("Save Profile", "Please save your profile before joining a club.")
            return
        selected = self.clubs_tree.focus()
        if not selected:
            messagebox.showwarning("No Club", "Please select a club first.")
            return
        club_id = self.clubs_tree.item(selected, "values")[0]
        try:
            role_id = self._member_role_id()
            self.cursor.execute(
                "CALL sp_enroll_student(%s, %s, %s)",
                (self.student[0], club_id, role_id),
            )
            self.conn.commit()
            self.refresh_all()
            messagebox.showinfo("Joined", "You joined the selected club.")
        except Exception as e:
            self.conn.rollback()
            messagebox.showerror("Join Error", str(e))

    def leave_selected_club(self):
        selected = self.memberships_tree.focus()
        if not selected:
            messagebox.showwarning("No Membership", "Please select a membership first.")
            return
        memb_id = self.memberships_tree.item(selected, "values")[0]
        if not messagebox.askyesno("Leave Club", "Mark this membership as inactive?"):
            return
        try:
            self.cursor.execute(
                "UPDATE membership SET memb_status = 'Inactive' WHERE memb_id = %s",
                (memb_id,),
            )
            self.conn.commit()
            self.refresh_all()
            messagebox.showinfo("Updated", "Membership marked as inactive.")
        except Exception as e:
            self.conn.rollback()
            messagebox.showerror("Leave Error", str(e))
