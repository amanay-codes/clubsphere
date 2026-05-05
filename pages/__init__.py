import tkinter as tk
from tkinter import ttk, messagebox
from database.connection import get_connection

BG      = "#F4F6F9"
WHITE   = "#FFFFFF"
GREEN   = "#1A4731"
ACCENT  = "#2E7D4F"
LIGHT   = "#E8F5E9"
TEXT    = "#222222"
RED     = "#C62828"


class BasePage(tk.Frame):
    """
    All pages inherit from this.
    Subclasses define:
        self.title_text  — page heading
        self.columns     — list of column names shown in the table
        self.fields      — list of (label, db_column) tuples for the form
        self.table_name  — SQL table name
        self.pk          — primary key column name
        self.select_query / self.insert_query — optional overrides
    """

    def __init__(self, parent):
        super().__init__(parent, bg=BG)
        self.conn   = get_connection()
        self.cursor = self.conn.cursor()
        self.entries = {}
        self._build()
        self.load_records()

    # ── UI skeleton ─────────────────────────────────────────────────
    def _build(self):
        # Header bar
        header = tk.Frame(self, bg=GREEN, height=55)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text=self.title_text, bg=GREEN, fg=WHITE,
                 font=("Helvetica", 16, "bold"), padx=20).pack(side="left", pady=10)

        # Body
        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=15)

        # Left — form panel
        form_panel = tk.Frame(body, bg=WHITE, relief="flat",
                              highlightbackground="#DDDDDD", highlightthickness=1)
        form_panel.pack(side="left", fill="y", padx=(0, 15), ipadx=15, ipady=15)

        tk.Label(form_panel, text="Form", bg=WHITE, fg=GREEN,
                 font=("Helvetica", 12, "bold")).grid(row=0, column=0, columnspan=2,
                                                       pady=(10, 8), padx=10)

        for i, (label, col) in enumerate(self.fields, start=1):
            tk.Label(form_panel, text=label + ":", bg=WHITE, fg=TEXT,
                     font=("Helvetica", 10), anchor="e").grid(
                         row=i, column=0, sticky="e", padx=(10, 5), pady=4)

            if hasattr(self, 'dropdowns') and col in self.dropdowns:
                var = tk.StringVar()
                cb  = ttk.Combobox(form_panel, textvariable=var,
                                   values=self.dropdowns[col], state="readonly", width=18)
                cb.grid(row=i, column=1, sticky="w", pady=4, padx=(0, 10))
                self.entries[col] = var
            else:
                ent = tk.Entry(form_panel, font=("Helvetica", 10), width=20,
                               relief="solid", bd=1)
                ent.grid(row=i, column=1, sticky="w", pady=4, padx=(0, 10))
                self.entries[col] = ent

        # Buttons
        btn_frame = tk.Frame(form_panel, bg=WHITE)
        btn_frame.grid(row=len(self.fields)+1, column=0, columnspan=2, pady=15)

        self._btn(btn_frame, "Insert",  ACCENT,  self.insert_record).pack(side="left", padx=4)
        self._btn(btn_frame, "Update",  "#1565C0", self.update_record).pack(side="left", padx=4)
        self._btn(btn_frame, "Delete",  RED,     self.delete_record).pack(side="left", padx=4)
        self._btn(btn_frame, "Clear",   "#555",  self.clear_form).pack(side="left", padx=4)

        # Search bar
        search_frame = tk.Frame(body, bg=BG)
        search_frame.pack(side="top", fill="x", anchor="n") if False else None

        # Right — table panel
        table_panel = tk.Frame(body, bg=WHITE, relief="flat",
                               highlightbackground="#DDDDDD", highlightthickness=1)
        table_panel.pack(side="left", fill="both", expand=True)

        # Search inside table panel
        sf = tk.Frame(table_panel, bg=WHITE)
        sf.pack(fill="x", padx=10, pady=(10, 5))
        tk.Label(sf, text="Search:", bg=WHITE, fg=TEXT,
                 font=("Helvetica", 10)).pack(side="left")
        self.search_var = tk.StringVar()
        self.search_var.trace("w", lambda *a: self.load_records())
        tk.Entry(sf, textvariable=self.search_var, font=("Helvetica", 10),
                 relief="solid", bd=1, width=25).pack(side="left", padx=6)
        self._btn(sf, "Refresh", ACCENT, self.load_records).pack(side="right", padx=6)

        # Treeview
        cols = self.columns
        self.tree = ttk.Treeview(table_panel, columns=cols, show="headings",
                                 selectmode="browse")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", background=GREEN, foreground=WHITE,
                        font=("Helvetica", 10, "bold"))
        style.configure("Treeview", rowheight=26, font=("Helvetica", 10))
        style.map("Treeview", background=[("selected", ACCENT)])

        for col in cols:
            self.tree.heading(col, text=col,
                              command=lambda c=col: self._sort(c))
            self.tree.column(col, width=120, anchor="center")

        self.tree.tag_configure("odd",  background=WHITE)
        self.tree.tag_configure("even", background=LIGHT)

        vsb = ttk.Scrollbar(table_panel, orient="vertical",   command=self.tree.yview)
        hsb = ttk.Scrollbar(table_panel, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        vsb.pack(side="right",  fill="y")
        hsb.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

    # ── helpers ─────────────────────────────────────────────────────
    def _btn(self, parent, text, color, cmd):
        return tk.Button(parent, text=text, bg=color, fg=WHITE,
                         font=("Helvetica", 9, "bold"), relief="flat",
                         padx=10, pady=5, cursor="hand2", command=cmd)

    def _get_values(self):
        result = []
        for _, col in self.fields:
            val = self.entries[col]
            result.append(val.get() if isinstance(val, tk.StringVar) else val.get())
        return result

    def clear_form(self):
        for val in self.entries.values():
            if isinstance(val, tk.StringVar):
                val.set("")
            else:
                val.delete(0, tk.END)

    def _on_select(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        self.clear_form()
        for i, (_, col) in enumerate(self.fields):
            if i < len(values):
                val = self.entries[col]
                if isinstance(val, tk.StringVar):
                    val.set(values[i])
                else:
                    val.insert(0, values[i])

    def _sort(self, col):
        data = [(self.tree.set(k, col), k) for k in self.tree.get_children("")]
        data.sort()
        for i, (_, k) in enumerate(data):
            self.tree.move(k, "", i)

    # ── CRUD ────────────────────────────────────────────────────────
    def load_records(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        try:
            search = self.search_var.get().strip() if hasattr(self, 'search_var') else ""
            query  = getattr(self, 'select_query',
                             f"SELECT {', '.join(self.columns)} FROM {self.table_name}")
            if search and hasattr(self, 'search_column'):
                query += f" WHERE CAST({self.search_column} AS TEXT) ILIKE %s"
                self.cursor.execute(query, (f"%{search}%",))
            else:
                self.cursor.execute(query)
            rows = self.cursor.fetchall()
            for i, row in enumerate(rows):
                tag = "even" if i % 2 == 0 else "odd"
                self.tree.insert("", "end", values=row, tags=(tag,))
        except Exception as e:
            messagebox.showerror("Load Error", str(e))
            self.conn.rollback()

    def insert_record(self):
        try:
            values = self._get_values()
            cols   = [col for _, col in self.fields]
            query  = f"INSERT INTO {self.table_name} ({', '.join(cols)}) VALUES ({', '.join(['%s']*len(cols))})"
            self.cursor.execute(query, values)
            self.conn.commit()
            self.load_records()
            self.clear_form()
            messagebox.showinfo("Success", "Record inserted successfully.")
        except Exception as e:
            messagebox.showerror("Insert Error", str(e))
            self.conn.rollback()

    def update_record(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Warning", "Please select a record to update.")
            return
        try:
            values   = self._get_values()
            pk_value = self.tree.item(selected, "values")[0]
            cols     = [col for _, col in self.fields]
            set_clause = ", ".join([f"{col} = %s" for col in cols])
            query = f"UPDATE {self.table_name} SET {set_clause} WHERE {self.pk} = %s"
            self.cursor.execute(query, values + [pk_value])
            self.conn.commit()
            self.load_records()
            messagebox.showinfo("Success", "Record updated successfully.")
        except Exception as e:
            messagebox.showerror("Update Error", str(e))
            self.conn.rollback()

    def delete_record(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Warning", "Please select a record to delete.")
            return
        pk_value = self.tree.item(selected, "values")[0]
        confirm  = messagebox.askyesno("Confirm Delete",
                                       f"Are you sure you want to delete record '{pk_value}'?")
        if confirm:
            try:
                self.cursor.execute(
                    f"DELETE FROM {self.table_name} WHERE {self.pk} = %s", (pk_value,))
                self.conn.commit()
                self.load_records()
                messagebox.showinfo("Deleted", "Record deleted successfully.")
            except Exception as e:
                messagebox.showerror("Delete Error", str(e))
                self.conn.rollback()