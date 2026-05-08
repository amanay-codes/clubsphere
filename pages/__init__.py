import tkinter as tk
from tkinter import ttk, messagebox
from database.connection import get_connection

# ── Full blue palette ─────────────────────────────────────────────
BG          = "#F0F4F8"
WHITE       = "#FFFFFF"
DARK_BLUE   = "#1A2A4A"
MID_BLUE    = "#2E4170"
ACCENT      = "#3B5BDB"
LIGHT_BLUE  = "#E8EEFF"
BORDER      = "#D0D7DE"
TEXT        = "#1A1A2E"
SUBTEXT     = "#6B7280"
RED         = "#DC2626"
BLUE        = "#1D4ED8"
HEADER_BG   = "#1A2A4A"


# ══════════════════════════════════════════════════════════════════
#  BASE PAGE  —  full CRUD
# ══════════════════════════════════════════════════════════════════
class BasePage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.conn      = get_connection()
        self.cursor    = self.conn.cursor()
        self.entries   = {}
        self._sort_col = None
        self._sort_asc = True
        self._build()
        self.load_records()

    def _build(self):
        # Header
        header = tk.Frame(self, bg=HEADER_BG, height=64)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text=self.title_text, bg=HEADER_BG, fg=WHITE,
                 font=("Segoe UI", 20, "bold"), padx=28).pack(side="left", pady=14)
        self.count_label = tk.Label(header, text="0 records",
                                    bg=ACCENT, fg=WHITE,
                                    font=("Segoe UI", 9, "bold"),
                                    padx=10, pady=3)
        self.count_label.pack(side="left", pady=20)

        # Body
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=18)

        # ── Form card ─────────────────────────────────────────────
        form_card = tk.Frame(body, bg=WHITE, relief="flat",
                             highlightbackground=BORDER, highlightthickness=1)
        form_card.pack(side="left", fill="y", padx=(0, 18))

        fh = tk.Frame(form_card, bg=DARK_BLUE, height=40)
        fh.pack(fill="x")
        fh.pack_propagate(False)
        tk.Label(fh, text="✏  Entry Form", bg=DARK_BLUE, fg=WHITE,
                 font=("Segoe UI", 11, "bold"), padx=14).pack(side="left", pady=8)

        ff = tk.Frame(form_card, bg=WHITE, padx=20, pady=16)
        ff.pack(fill="both")

        for i, (label, col) in enumerate(self.fields):
            tk.Label(ff, text=label, bg=WHITE, fg=SUBTEXT,
                     font=("Segoe UI", 9), anchor="w").grid(
                         row=i*2, column=0, sticky="w", pady=(8, 1))
            if hasattr(self, 'dropdowns') and col in self.dropdowns:
                var = tk.StringVar()
                fb  = tk.Frame(ff, bg=BORDER, pady=1, padx=1)
                fb.grid(row=i*2+1, column=0, sticky="ew", pady=(0, 2))
                cb  = ttk.Combobox(fb, textvariable=var,
                                   values=self.dropdowns[col],
                                   state="readonly", width=22,
                                   font=("Segoe UI", 10))
                cb.pack()
                self.entries[col] = var
            else:
                fb  = tk.Frame(ff, bg=BORDER, pady=1, padx=1)
                fb.grid(row=i*2+1, column=0, sticky="ew", pady=(0, 2))
                ent = tk.Entry(fb, font=("Segoe UI", 10), width=24,
                               relief="flat", bg=WHITE, fg=TEXT,
                               insertbackground=DARK_BLUE)
                ent.pack(ipady=5, padx=1)
                self.entries[col] = ent

        # Buttons
        bf = tk.Frame(form_card, bg=WHITE, pady=16, padx=20)
        bf.pack(fill="x")
        buttons = [
            ("  Insert", ACCENT,    self.insert_record),
            ("  Update", BLUE,      self.update_record),
            ("  Delete", RED,       self.delete_record),
            ("  Clear",  "#6B7280", self.clear_form),
        ]
        for i, (txt, color, cmd) in enumerate(buttons):
            r, c = divmod(i, 2)
            btn = tk.Button(bf, text=txt, bg=color, fg=WHITE,
                            font=("Segoe UI", 10, "bold"), relief="flat",
                            cursor="hand2", padx=14, pady=7,
                            activebackground=color, activeforeground=WHITE,
                            command=cmd)
            btn.grid(row=r, column=c, padx=4, pady=4, sticky="ew")
            bf.columnconfigure(c, weight=1)
            btn.bind("<Enter>", lambda e, b=btn, cl=color: b.config(bg=self._darken(cl)))
            btn.bind("<Leave>", lambda e, b=btn, cl=color: b.config(bg=cl))

        # ── Table card ────────────────────────────────────────────
        tc = tk.Frame(body, bg=WHITE, relief="flat",
                      highlightbackground=BORDER, highlightthickness=1)
        tc.pack(side="left", fill="both", expand=True)

        th = tk.Frame(tc, bg=WHITE, pady=10, padx=16)
        th.pack(fill="x")
        tk.Label(th, text="Records", bg=WHITE, fg=DARK_BLUE,
                 font=("Segoe UI", 12, "bold")).pack(side="left")

        sf = tk.Frame(th, bg=WHITE)
        sf.pack(side="right")
        tk.Label(sf, text="🔍", bg=WHITE, font=("Segoe UI", 11)).pack(
            side="left", padx=(0, 4))
        sb = tk.Frame(sf, bg=BORDER, pady=1, padx=1)
        sb.pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self.load_records())
        tk.Entry(sb, textvariable=self.search_var, font=("Segoe UI", 10),
                 relief="flat", width=20, bg=WHITE, fg=TEXT).pack(ipady=5, padx=2)
        tk.Button(sf, text="↺  Refresh", bg=DARK_BLUE, fg=WHITE,
                  font=("Segoe UI", 9, "bold"), relief="flat",
                  cursor="hand2", padx=12, pady=6,
                  command=self.load_records).pack(side="left", padx=(8, 0))

        tk.Frame(tc, bg=BORDER, height=1).pack(fill="x")

        tf = tk.Frame(tc, bg=WHITE)
        tf.pack(fill="both", expand=True)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Custom.Treeview",
                        background=WHITE, foreground=TEXT,
                        rowheight=34, fieldbackground=WHITE,
                        font=("Segoe UI", 10), borderwidth=0)
        style.configure("Custom.Treeview.Heading",
                        background=DARK_BLUE, foreground=WHITE,
                        font=("Segoe UI", 10, "bold"),
                        relief="flat", padding=10)
        style.map("Custom.Treeview",
                  background=[("selected", LIGHT_BLUE)],
                  foreground=[("selected", DARK_BLUE)])
        style.map("Custom.Treeview.Heading",
                  background=[("active", MID_BLUE)])

        self.tree = ttk.Treeview(tf, columns=self.columns,
                                 show="headings", selectmode="browse",
                                 style="Custom.Treeview")
        for col in self.columns:
            self.tree.heading(col, text=f"  {col.upper()}  ",
                              command=lambda c=col: self._sort(c))
            self.tree.column(col, width=130, anchor="center", minwidth=80)
        self.tree.tag_configure("odd",  background=WHITE)
        self.tree.tag_configure("even", background="#F5F7FF")

        vsb = ttk.Scrollbar(tf, orient="vertical",   command=self.tree.yview)
        hsb = ttk.Scrollbar(tf, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side="right",  fill="y")
        hsb.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

    # ── Helpers ───────────────────────────────────────────────────
    def _darken(self, hex_color):
        try:
            h = hex_color.lstrip("#")
            r, g, b = int(h[0:2],16), int(h[2:4],16), int(h[4:6],16)
            return f"#{max(0,r-30):02x}{max(0,g-30):02x}{max(0,b-30):02x}"
        except:
            return hex_color

    def _get_values(self):
        return [
            v.get() if isinstance(v, tk.StringVar) else v.get()
            for _, col in self.fields
            for v in [self.entries[col]]
        ]

    def clear_form(self):
        for v in self.entries.values():
            v.set("") if isinstance(v, tk.StringVar) else v.delete(0, tk.END)

    def _on_select(self, event):
        sel = self.tree.focus()
        if not sel:
            return
        values  = self.tree.item(sel, "values")
        col_map = {col: i for i, col in enumerate(self.columns)}
        self.clear_form()
        for _, col in self.fields:
            idx = col_map.get(col)
            if idx is not None and idx < len(values):
                v = self.entries[col]
                if isinstance(v, tk.StringVar):
                    v.set(str(values[idx]))
                else:
                    v.insert(0, str(values[idx]))

    def _sort(self, col):
        if self._sort_col == col:
            self._sort_asc = not self._sort_asc
        else:
            self._sort_col, self._sort_asc = col, True
        data = [(self.tree.set(k, col), k) for k in self.tree.get_children("")]
        try:
            data.sort(key=lambda x: float(x[0]) if x[0] else 0,
                      reverse=not self._sort_asc)
        except ValueError:
            data.sort(key=lambda x: x[0].lower(), reverse=not self._sort_asc)
        for i, (_, k) in enumerate(data):
            self.tree.move(k, "", i)
            self.tree.item(k, tags=("even" if i % 2 == 0 else "odd",))

    # ── CRUD ──────────────────────────────────────────────────────
    def load_records(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            search = self.search_var.get().strip() if hasattr(self, 'search_var') else ""
            query  = getattr(self, 'select_query',
                             f"SELECT {', '.join(self.columns)} FROM {self.table_name}")
            if search and hasattr(self, 'search_column'):
                query += (" AND " if "WHERE" in query.upper() else " WHERE ")
                query += f"CAST({self.search_column} AS TEXT) ILIKE %s"
                self.cursor.execute(query, (f"%{search}%",))
            else:
                self.cursor.execute(query)
            rows = self.cursor.fetchall()
            for i, row in enumerate(rows):
                self.tree.insert("", "end", values=row,
                                 tags=("even" if i % 2 == 0 else "odd",))
            self.count_label.config(
                text=f"  {len(rows)} record{'s' if len(rows) != 1 else ''}  ")
        except Exception as e:
            messagebox.showerror("Load Error", str(e))
            self.conn.rollback()

    def insert_record(self):
        try:
            values = self._get_values()
            cols   = [col for _, col in self.fields]
            self.cursor.execute(
                f"INSERT INTO {self.table_name} ({', '.join(cols)}) "
                f"VALUES ({', '.join(['%s']*len(cols))})", values)
            self.conn.commit()
            self.load_records()
            self.clear_form()
            messagebox.showinfo("✓ Success", "Record inserted successfully.")
        except Exception as e:
            messagebox.showerror("Insert Error", str(e))
            self.conn.rollback()

    def update_record(self):
        sel = self.tree.focus()
        if not sel:
            messagebox.showwarning("No Selection", "Please click a row first.")
            return
        try:
            values     = self._get_values()
            pk_value   = self.tree.item(sel, "values")[0]
            cols       = [col for _, col in self.fields]
            set_clause = ", ".join([f"{col} = %s" for col in cols])
            self.cursor.execute(
                f"UPDATE {self.table_name} SET {set_clause} WHERE {self.pk} = %s",
                values + [pk_value])
            self.conn.commit()
            self.load_records()
            messagebox.showinfo("✓ Updated", "Record updated successfully.")
        except Exception as e:
            messagebox.showerror("Update Error", str(e))
            self.conn.rollback()

    def delete_record(self):
        sel = self.tree.focus()
        if not sel:
            messagebox.showwarning("No Selection", "Please click a row first.")
            return
        pk_value = self.tree.item(sel, "values")[0]
        if messagebox.askyesno("Confirm Delete",
                               f"Delete record '{pk_value}'?\nThis cannot be undone."):
            try:
                self.cursor.execute(
                    f"DELETE FROM {self.table_name} WHERE {self.pk} = %s", (pk_value,))
                self.conn.commit()
                self.load_records()
                messagebox.showinfo("Deleted", "Record deleted.")
            except Exception as e:
                messagebox.showerror("Delete Error", str(e))
                self.conn.rollback()


# ══════════════════════════════════════════════════════════════════
#  VIEW PAGE  —  read-only
# ══════════════════════════════════════════════════════════════════
class ViewPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.conn      = get_connection()
        self.cursor    = self.conn.cursor()
        self._sort_col = None
        self._sort_asc = True
        self._build()
        self.load_records()

    def _build(self):
        # Header
        header = tk.Frame(self, bg=HEADER_BG, height=64)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text=self.title_text, bg=HEADER_BG, fg=WHITE,
                 font=("Segoe UI", 20, "bold"), padx=28).pack(side="left", pady=10)
        tk.Label(header, text="VIEW", bg=ACCENT, fg=WHITE,
                 font=("Segoe UI", 8, "bold"), padx=8, pady=3).pack(side="left", pady=20)
        self.count_label = tk.Label(header, text="0 records",
                                    bg=MID_BLUE, fg=WHITE,
                                    font=("Segoe UI", 9, "bold"),
                                    padx=10, pady=3)
        self.count_label.pack(side="left", pady=20, padx=8)

        # Subtitle
        sub = tk.Frame(self, bg=LIGHT_BLUE, height=36)
        sub.pack(fill="x")
        sub.pack_propagate(False)
        tk.Label(sub, text=f"  📋  {self.subtitle}",
                 bg=LIGHT_BLUE, fg=DARK_BLUE,
                 font=("Segoe UI", 9, "italic"), padx=20).pack(side="left", pady=8)
        tk.Label(sub, text="Read-only  •  Joined from multiple tables",
                 bg=LIGHT_BLUE, fg=SUBTEXT,
                 font=("Segoe UI", 9), padx=10).pack(side="right", pady=8)

        # Body
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=24, pady=18)

        tc = tk.Frame(body, bg=WHITE, relief="flat",
                      highlightbackground=BORDER, highlightthickness=1)
        tc.pack(fill="both", expand=True)

        tb = tk.Frame(tc, bg=WHITE, pady=10, padx=16)
        tb.pack(fill="x")
        tk.Label(tb, text="Results", bg=WHITE, fg=DARK_BLUE,
                 font=("Segoe UI", 12, "bold")).pack(side="left")

        sf = tk.Frame(tb, bg=WHITE)
        sf.pack(side="right")
        tk.Label(sf, text="🔍", bg=WHITE, font=("Segoe UI", 11)).pack(
            side="left", padx=(0, 4))
        sb = tk.Frame(sf, bg=BORDER, pady=1, padx=1)
        sb.pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self.load_records())
        tk.Entry(sb, textvariable=self.search_var, font=("Segoe UI", 10),
                 relief="flat", width=22, bg=WHITE, fg=TEXT).pack(ipady=5, padx=2)
        tk.Button(sf, text="↺  Refresh", bg=DARK_BLUE, fg=WHITE,
                  font=("Segoe UI", 9, "bold"), relief="flat",
                  cursor="hand2", padx=12, pady=6,
                  command=self.load_records).pack(side="left", padx=(8, 0))

        tk.Frame(tc, bg=BORDER, height=1).pack(fill="x")

        tf = tk.Frame(tc, bg=WHITE)
        tf.pack(fill="both", expand=True)

        style = ttk.Style()
        style.configure("View.Treeview",
                        background=WHITE, foreground=TEXT,
                        rowheight=34, fieldbackground=WHITE,
                        font=("Segoe UI", 10), borderwidth=0)
        style.configure("View.Treeview.Heading",
                        background=DARK_BLUE, foreground=WHITE,
                        font=("Segoe UI", 10, "bold"),
                        relief="flat", padding=10)
        style.map("View.Treeview",
                  background=[("selected", LIGHT_BLUE)],
                  foreground=[("selected", DARK_BLUE)])

        self.tree = ttk.Treeview(tf, columns=self.columns,
                                 show="headings", selectmode="browse",
                                 style="View.Treeview")
        for col in self.columns:
            self.tree.heading(col, text=f"  {col.upper()}  ",
                              command=lambda c=col: self._sort(c))
            self.tree.column(col, width=150, anchor="center", minwidth=80)
        self.tree.tag_configure("odd",  background=WHITE)
        self.tree.tag_configure("even", background="#F5F7FF")

        vsb = ttk.Scrollbar(tf, orient="vertical",   command=self.tree.yview)
        hsb = ttk.Scrollbar(tf, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side="right",  fill="y")
        hsb.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)

    def load_records(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            search = self.search_var.get().strip()
            query  = f"SELECT {', '.join(self.columns)} FROM {self.view_name}"
            if search:
                query += f" WHERE CAST({self.search_column} AS TEXT) ILIKE %s"
                self.cursor.execute(query, (f"%{search}%",))
            else:
                self.cursor.execute(query)
            rows = self.cursor.fetchall()
            for i, row in enumerate(rows):
                self.tree.insert("", "end", values=row,
                                 tags=("even" if i % 2 == 0 else "odd",))
            self.count_label.config(
                text=f"  {len(rows)} record{'s' if len(rows) != 1 else ''}  ")
        except Exception as e:
            messagebox.showerror("Load Error", str(e))
            self.conn.rollback()

    def _sort(self, col):
        if self._sort_col == col:
            self._sort_asc = not self._sort_asc
        else:
            self._sort_col, self._sort_asc = col, True
        data = [(self.tree.set(k, col), k) for k in self.tree.get_children("")]
        try:
            data.sort(key=lambda x: float(x[0]) if x[0] else 0,
                      reverse=not self._sort_asc)
        except ValueError:
            data.sort(key=lambda x: x[0].lower(), reverse=not self._sort_asc)
        for i, (_, k) in enumerate(data):
            self.tree.move(k, "", i)
            self.tree.item(k, tags=("even" if i % 2 == 0 else "odd",))


# ══════════════════════════════════════════════════════════════════
#  PROCEDURE PAGE  —  calls a stored procedure
# ══════════════════════════════════════════════════════════════════
class ProcedurePage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.conn    = get_connection()
        self.cursor  = self.conn.cursor()
        self.entries = {}
        self._build()

    def _build(self):
        # Header
        header = tk.Frame(self, bg=HEADER_BG, height=64)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text=self.title_text, bg=HEADER_BG, fg=WHITE,
                 font=("Segoe UI", 20, "bold"), padx=28).pack(side="left", pady=10)
        tk.Label(header, text="PROCEDURE", bg=BLUE, fg=WHITE,
                 font=("Segoe UI", 8, "bold"), padx=8, pady=3).pack(side="left", pady=20)

        # Subtitle
        sub = tk.Frame(self, bg=LIGHT_BLUE, height=36)
        sub.pack(fill="x")
        sub.pack_propagate(False)
        tk.Label(sub, text=f"  ⚙  {self.subtitle}",
                 bg=LIGHT_BLUE, fg=DARK_BLUE,
                 font=("Segoe UI", 9, "italic"), padx=20).pack(side="left", pady=8)

        # Centered card
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True)

        card = tk.Frame(body, bg=WHITE, relief="flat",
                        highlightbackground=BORDER, highlightthickness=1)
        card.place(relx=0.5, rely=0.5, anchor="center")

        ch = tk.Frame(card, bg=DARK_BLUE, height=44)
        ch.pack(fill="x")
        ch.pack_propagate(False)
        tk.Label(ch, text=f"  CALL {self.procedure_name}()",
                 bg=DARK_BLUE, fg=WHITE,
                 font=("Segoe UI", 11, "bold"), padx=16).pack(side="left", pady=10)

        ff = tk.Frame(card, bg=WHITE, padx=32, pady=24)
        ff.pack()

        for i, (label, key) in enumerate(self.fields):
            tk.Label(ff, text=label, bg=WHITE, fg=SUBTEXT,
                     font=("Segoe UI", 9), anchor="w").grid(
                         row=i*2, column=0, sticky="w", pady=(10, 1))
            if hasattr(self, 'dropdowns') and key in self.dropdowns:
                var = tk.StringVar()
                fb  = tk.Frame(ff, bg=BORDER, pady=1, padx=1)
                fb.grid(row=i*2+1, column=0, sticky="ew")
                cb  = ttk.Combobox(fb, textvariable=var,
                                   values=self.dropdowns[key],
                                   state="readonly", width=28,
                                   font=("Segoe UI", 10))
                cb.pack()
                self.entries[key] = var
            else:
                fb  = tk.Frame(ff, bg=BORDER, pady=1, padx=1)
                fb.grid(row=i*2+1, column=0, sticky="ew")
                ent = tk.Entry(fb, font=("Segoe UI", 10), width=30,
                               relief="flat", bg=WHITE, fg=TEXT,
                               insertbackground=DARK_BLUE)
                ent.pack(ipady=6, padx=1)
                self.entries[key] = ent

        bf = tk.Frame(card, bg=WHITE, pady=20, padx=32)
        bf.pack(fill="x")
        exec_btn = tk.Button(
            bf, text="▶   Execute Procedure",
            bg=DARK_BLUE, fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat", cursor="hand2",
            padx=20, pady=10,
            command=self._execute)
        exec_btn.pack(side="left", padx=(0, 10))
        exec_btn.bind("<Enter>", lambda e: exec_btn.config(bg=MID_BLUE))
        exec_btn.bind("<Leave>", lambda e: exec_btn.config(bg=DARK_BLUE))

        tk.Button(bf, text="Clear", bg="#6B7280", fg=WHITE,
                  font=("Segoe UI", 10), relief="flat",
                  cursor="hand2", padx=14, pady=10,
                  command=self._clear).pack(side="left")

        self.result_label = tk.Label(card, text="", bg=WHITE,
                                     font=("Segoe UI", 10), pady=10)
        self.result_label.pack()

    def _clear(self):
        for v in self.entries.values():
            v.set("") if isinstance(v, tk.StringVar) else v.delete(0, tk.END)
        self.result_label.config(text="", fg=TEXT)

    def _execute(self):
        try:
            params = [
                self.entries[k].get() if isinstance(self.entries[k], tk.StringVar)
                else self.entries[k].get()
                for k in self.param_keys
            ]
            placeholders = ", ".join(["%s"] * len(params))
            self.cursor.execute(
                f"CALL {self.procedure_name}({placeholders})", params)
            self.conn.commit()
            self.result_label.config(
                text="✓  Procedure executed successfully.", fg="#1D4ED8")
            messagebox.showinfo("✓ Success",
                                f"{self.procedure_name} executed successfully.")
        except Exception as e:
            self.conn.rollback()
            self.result_label.config(text=f"✗  Error: {e}", fg=RED)
            messagebox.showerror("Procedure Error", str(e))