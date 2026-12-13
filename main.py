
import tkinter as tk
from tkinter import ttk, messagebox

from database import create_tables
from books import (
    add_book, show_books, search_book,
    update_book, delete_book
)
from students import (
    add_student, show_students, search_student,
    update_student, delete_student
)
from issue_return import issue_book, return_book, show_issued_books


class LibraryManagementSystem:

    def __init__(self, root):

        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1120x760")
        self.root.minsize(900, 620)
        self.root.configure(bg="#101012")

        self._configure_styles()
        self._button_animation_ids = {}
        self._button_hover_colors = {}

        create_tables()

        header = tk.Frame(root, bg="#101012", padx=28, pady=18)
        header.pack(fill="x")

        title_block = tk.Frame(header, bg="#101012")
        title_block.pack(side="left")
        tk.Label(
            title_block,
            text="LIBRARY MANAGEMENT",
            font=("Arial", 19, "bold"),
            bg="#101012",
            fg="#e1bd58"
        ).pack(anchor="w")
        tk.Label(
            title_block,
            text="A smarter space to manage books, members and lending",
            font=("Arial", 10),
            bg="#101012",
            fg="#b7ad91"
        ).pack(anchor="w", pady=(4, 0))

        tk.Label(
            header,
            text="●  SYSTEM READY",
            font=("Arial", 9, "bold"),
            bg="#101012",
            fg="#e1bd58"
        ).pack(side="right", anchor="center")

        self.accent_canvas = tk.Canvas(
            root,
            height=5,
            bg="#302816",
            highlightthickness=0
        )
        self.accent_canvas.pack(fill="x")
        self._accent_position = -220
        self._accent_palette = ("#9f7920", "#d4af37", "#f7e29b", "#c39a2e")
        self._animate_accent()

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=(16, 10))

        self.book_tab = ttk.Frame(self.tabs, padding=16, style="Page.TFrame")
        self.student_tab = ttk.Frame(self.tabs, padding=16, style="Page.TFrame")
        self.issue_tab = ttk.Frame(self.tabs, padding=16, style="Page.TFrame")
        self.history_tab = ttk.Frame(self.tabs, padding=16, style="Page.TFrame")

        self.tabs.add(self.book_tab, text="Books")
        self.tabs.add(self.student_tab, text="Students")
        self.tabs.add(self.issue_tab, text="Issue Book")
        self.tabs.add(self.history_tab, text="Return / History")

        self.create_book_tab()
        self.create_student_tab()
        self.create_issue_tab()
        self.create_history_tab()

        self.refresh_all()

        ttk.Label(
            root,
            text="LIBRARY DESK   •   Manage your collection with confidence",
            style="Status.TLabel"
        ).pack(fill="x", padx=20, pady=(0, 10))

    def _configure_styles(self):

        style = ttk.Style(self.root)
        if "clam" in style.theme_names():
            style.theme_use("clam")

        style.configure("TFrame", background="#101012")
        style.configure("Page.TFrame", background="#101012")
        style.configure(
            "TLabel",
            background="#101012",
            foreground="#eee7d2",
            font=("Arial", 10)
        )
        style.configure(
            "TNotebook",
            background="#101012",
            borderwidth=0,
            tabmargins=(0, 0, 0, 0)
        )
        style.configure(
            "TNotebook.Tab",
            background="#232326",
            foreground="#c1b895",
            padding=(18, 11),
            font=("Arial", 10, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", "#1b1b1e"), ("active", "#302816")],
            foreground=[("selected", "#e1bd58"), ("active", "#f0d783")]
        )
        style.configure(
            "TLabelframe",
            background="#1b1b1e",
            bordercolor="#66521f",
            relief="solid",
            padding=12
        )
        style.configure(
            "TLabelframe.Label",
            background="#1b1b1e",
            foreground="#e1bd58",
            font=("Arial", 10, "bold")
        )
        style.configure(
            "Card.TLabel",
            background="#1b1b1e",
            foreground="#eee7d2",
            font=("Arial", 10)
        )
        style.configure(
            "TEntry",
            fieldbackground="#242427",
            foreground="#f2ecd9",
            insertcolor="#e1bd58",
            padding=(9, 8),
            bordercolor="#66521f"
        )
        style.configure(
            "Treeview",
            background="#19191c",
            fieldbackground="#19191c",
            foreground="#eee7d2",
            rowheight=34,
            font=("Arial", 10),
            borderwidth=0
        )
        style.configure(
            "Treeview.Heading",
            background="#302816",
            foreground="#f0d783",
            padding=(8, 10),
            font=("Arial", 9, "bold"),
            relief="flat"
        )
        style.map(
            "Treeview",
            background=[("selected", "#51421d")],
            foreground=[("selected", "#fff4d2")]
        )
        style.configure(
            "Vertical.TScrollbar",
            background="#6f5b25",
            troughcolor="#19191c",
            borderwidth=0,
            arrowsize=12
        )
        style.configure(
            "Horizontal.TScrollbar",
            background="#6f5b25",
            troughcolor="#19191c",
            borderwidth=0,
            arrowsize=12
        )
        style.configure(
            "Status.TLabel",
            background="#101012",
            foreground="#a99d78",
            font=("Arial", 9)
        )
        style.configure(
            "Hint.TLabel",
            background="#101012",
            foreground="#b7ad91",
            font=("Arial", 9)
        )

    def _animate_accent(self):

        width = self.accent_canvas.winfo_width()
        if width > 1:
            self.accent_canvas.delete("glow")
            segment_width = 42
            self._accent_position = (self._accent_position + 5) % (width + 220) - 220
            phase = (self._accent_position % 720) / 720 * len(self._accent_palette)

            for segment in range(5):
                position = (phase + segment * 0.12) % len(self._accent_palette)
                color_index = int(position)
                blend = position - color_index
                start = self._accent_palette[color_index]
                end = self._accent_palette[(color_index + 1) % len(self._accent_palette)]
                color = self._blend_color(start, end, blend)
                x1 = self._accent_position + segment * segment_width
                self.accent_canvas.create_rectangle(
                    x1,
                    0,
                    x1 + segment_width + 1,
                    5,
                    fill=color,
                    outline="",
                    tags="glow"
                )

        self.root.after(30, self._animate_accent)

    @staticmethod
    def _blend_color(start, end, amount):

        start_rgb = tuple(int(start[index:index + 2], 16) for index in (1, 3, 5))
        end_rgb = tuple(int(end[index:index + 2], 16) for index in (1, 3, 5))
        blended = tuple(
            round(first + (second - first) * amount)
            for first, second in zip(start_rgb, end_rgb)
        )
        return "#{:02x}{:02x}{:02x}".format(*blended)

    def _create_button(self, parent, text, command, variant="primary"):

        palettes = {
            "primary": ("#d4af37", "#f0d783", "#17130a"),
            "secondary": ("#29261d", "#40371f", "#e6ce82"),
            "danger": ("#622b29", "#843b36", "#fff0df")
        }
        background, hover, foreground = palettes[variant]
        button = tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 9, "bold"),
            bg=background,
            fg=foreground,
            activebackground=hover,
            activeforeground=foreground,
            relief="flat",
            borderwidth=0,
            padx=12,
            pady=8,
            cursor="hand2",
            highlightthickness=0
        )
        self._button_animation_ids[button] = None
        self._button_hover_colors[button] = (background, hover)
        button.bind("<Enter>", self._on_button_enter)
        button.bind("<Leave>", self._on_button_leave)
        return button

    def _on_button_enter(self, event):

        button = event.widget
        self._animate_button_color(
            button,
            self._button_hover_colors[button][1]
        )

    def _on_button_leave(self, event):

        button = event.widget
        self._animate_button_color(
            button,
            self._button_hover_colors[button][0]
        )

    def _animate_button_color(self, button, target):

        after_id = self._button_animation_ids.get(button)
        if after_id is not None:
            button.after_cancel(after_id)

        start = button.cget("bg")
        if start == target:
            self._button_animation_ids[button] = None
            return

        def transition(frame=1):
            button.configure(bg=self._blend_color(start, target, frame / 8))
            if frame < 8:
                self._button_animation_ids[button] = button.after(
                    12,
                    lambda: transition(frame + 1)
                )
            else:
                self._button_animation_ids[button] = None

        transition()

    # Create table
    def create_tree(self, parent, columns, headings):

        table_frame = ttk.Frame(parent, style="Page.TFrame")
        table_frame.pack(fill="both", expand=True, pady=10)

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        column_widths = {
            "id": 90,
            "title": 200,
            "author": 170,
            "quantity": 100,
            "name": 160,
            "father_name": 160,
            "class_name": 150,
            "branch": 150,
            "academic_year": 110,
            "mobile": 130,
            "address": 240,
            "issue_id": 95,
            "book": 190,
            "student_id": 115,
            "student": 150,
            "issue_date": 120,
            "return_date": 120,
            "status": 110
        }
        for col, heading in zip(columns, headings):
            tree.heading(col, text=heading)
            tree.column(
                col,
                width=column_widths.get(col, 140),
                anchor="center",
                stretch=True
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=tree.yview
        )
        horizontal_scrollbar = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=tree.xview
        )
        tree.configure(
            yscrollcommand=scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )
        tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        horizontal_scrollbar.grid(row=1, column=0, sticky="ew")
        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)
        tree.tag_configure("even", background="#19191c")
        tree.tag_configure("odd", background="#22211d")

        return tree

    # Display records
    def fill_tree(self, tree, records):

        for item in tree.get_children():
            tree.delete(item)

        for index, record in enumerate(records):
            tree.insert(
                "",
                "end",
                values=record,
                tags=("even" if index % 2 == 0 else "odd",)
            )

    # BOOK MANAGEMENT
    def create_book_tab(self):

        form = ttk.LabelFrame(
            self.book_tab,
            text="Add / Update Book",
            padding=14
        )
        form.pack(fill="x")

        self.book_id = tk.StringVar()
        self.book_title = tk.StringVar()
        self.book_author = tk.StringVar()
        self.book_quantity = tk.StringVar()

        fields = [
            ("Book ID (select to update)", self.book_id),
            ("Title", self.book_title),
            ("Author", self.book_author),
            ("Quantity", self.book_quantity)
        ]

        for label, variable in fields:
            ttk.Label(
                form,
                text=label,
                style="Card.TLabel"
            ).pack(side="left", padx=4)
            ttk.Entry(
                form,
                textvariable=variable,
                width=16
            ).pack(side="left", padx=4)

        self._create_button(
            form,
            text="Add Book",
            command=self.add_new_book
        ).pack(side="left", padx=4)

        self._create_button(
            form,
            text="Update Book",
            command=self.update_existing_book
        ).pack(side="left", padx=4)

        ttk.Label(
            self.book_tab,
            text="New books receive a unique Book ID automatically.",
            style="Hint.TLabel"
        ).pack(anchor="w", pady=(8, 0))

        search_frame = ttk.Frame(self.book_tab)
        search_frame.pack(fill="x", pady=10)

        self.book_search = tk.StringVar()

        ttk.Entry(
            search_frame,
            textvariable=self.book_search,
            width=30
        ).pack(side="left", padx=5)

        self._create_button(
            search_frame,
            text="Search",
            command=self.search_books
        ).pack(side="left")

        self._create_button(
            search_frame,
            text="Show All",
            command=self.refresh_books,
            variant="secondary"
        ).pack(side="left", padx=5)

        self._create_button(
            search_frame,
            text="Delete Selected",
            command=self.remove_book,
            variant="danger"
        ).pack(side="right")

        self.book_tree = self.create_tree(
            self.book_tab,
            ("id", "title", "author", "quantity"),
            ("Book ID", "Title", "Author", "Quantity")
        )

        self.book_tree.bind(
            "<<TreeviewSelect>>",
            self.select_book
        )

    def add_new_book(self):

        try:
            title = self.book_title.get().strip()
            author = self.book_author.get().strip()
            quantity = int(self.book_quantity.get())

            if not title or not author or quantity < 0:
                raise ValueError

            add_book(title, author, quantity)

            messagebox.showinfo("Success", "Book added successfully!")
            self.refresh_all()
            self.clear_book_fields()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid title, author and non-negative quantity."
            )

    def select_book(self, event):

        tree = event.widget
        selected = tree.selection()

        if selected:
            values = tree.item(selected[0], "values")

            self.book_id.set(values[0])
            self.book_title.set(values[1])
            self.book_author.set(values[2])
            self.book_quantity.set(values[3])

    def update_existing_book(self):

        try:
            book_id = int(self.book_id.get())
            quantity = int(self.book_quantity.get())

            if not self.book_title.get().strip() or not self.book_author.get().strip() or quantity < 0:
                raise ValueError

            success = update_book(
                book_id,
                self.book_title.get().strip(),
                self.book_author.get().strip(),
                quantity
            )

            if success:
                messagebox.showinfo("Success", "Book updated!")
            else:
                messagebox.showerror("Error", "Book ID not found!")

            self.refresh_all()

        except ValueError:
            messagebox.showerror("Error", "Enter valid book details.")

    def search_books(self):

        keyword = self.book_search.get().strip()

        records = search_book(keyword)
        self.fill_tree(self.book_tree, records)

    def remove_book(self):

        selected = self.book_tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a book first.")
            return

        book_id = self.book_tree.item(
            selected[0], "values"
        )[0]

        if messagebox.askyesno("Confirm", "Delete this book?"):

            if delete_book(book_id):
                messagebox.showinfo("Success", "Book deleted!")
            else:
                messagebox.showerror(
                    "Error",
                    "Book has active issue records or was not found."
                )

            self.refresh_all()

    def clear_book_fields(self):

        self.book_id.set("")
        self.book_title.set("")
        self.book_author.set("")
        self.book_quantity.set("")

    def refresh_books(self):

        self.fill_tree(
            self.book_tree,
            show_books()
        )

    # STUDENT MANAGEMENT
    def create_student_tab(self):

        form = ttk.LabelFrame(
            self.student_tab,
            text="Student Profile",
            padding=14
        )
        form.pack(fill="x")

        self.student_roll_number = tk.StringVar()
        self.student_name = tk.StringVar()
        self.student_father_name = tk.StringVar()
        self.student_class = tk.StringVar()
        self.student_branch = tk.StringVar()
        self.student_year = tk.StringVar()
        self.student_mobile = tk.StringVar()
        self._selected_student_roll_number = None

        fields = (
            ("Roll Number (1–10 digits)", self.student_roll_number),
            ("Student Name", self.student_name),
            ("Father's Name", self.student_father_name),
            ("Class / Course", self.student_class),
            ("Branch", self.student_branch),
            ("Academic Year", self.student_year),
            ("Mobile Number", self.student_mobile)
        )
        for index, (label, variable) in enumerate(fields):
            row = (index // 4) * 2
            column = index % 4
            ttk.Label(
                form,
                text=label,
                style="Card.TLabel"
            ).grid(row=row, column=column, sticky="w", padx=5)
            entry = ttk.Entry(
                form,
                textvariable=variable,
                width=22
            )
            entry.grid(
                row=row + 1,
                column=column,
                sticky="ew",
                padx=5,
                pady=(4, 8)
            )
            if index == 0:
                self.student_roll_entry = entry
            form.columnconfigure(column, weight=1)

        ttk.Label(
            form,
            text="Address",
            style="Card.TLabel"
        ).grid(row=4, column=0, columnspan=4, sticky="w", padx=5)
        self.student_address = tk.Text(
            form,
            height=2,
            wrap="word",
            bg="#242427",
            fg="#f2ecd9",
            insertbackground="#e1bd58",
            selectbackground="#66521f",
            relief="flat",
            borderwidth=0,
            font=("Arial", 10)
        )
        self.student_address.grid(
            row=5,
            column=0,
            columnspan=4,
            sticky="ew",
            padx=5,
            pady=(4, 8)
        )

        self._create_button(
            form,
            text="Register",
            command=self.register_student
        ).grid(row=6, column=1, sticky="ew", padx=5, pady=(4, 0))
        self._create_button(
            form,
            text="Update Profile",
            command=self.update_selected_student,
            variant="secondary"
        ).grid(row=6, column=2, sticky="ew", padx=5, pady=(4, 0))
        self._create_button(
            form,
            text="Clear Form",
            command=self.clear_student_form,
            variant="secondary"
        ).grid(row=6, column=3, sticky="ew", padx=5, pady=(4, 0))

        search_frame = ttk.Frame(self.student_tab)
        search_frame.pack(fill="x", pady=10)

        self.student_search = tk.StringVar()

        ttk.Entry(
            search_frame,
            textvariable=self.student_search,
            width=30
        ).pack(side="left", padx=5)

        self._create_button(
            search_frame,
            text="Search Student",
            command=self.search_students
        ).pack(side="left")

        self._create_button(
            search_frame,
            text="Show All",
            command=self.show_all_students,
            variant="secondary"
        ).pack(side="left", padx=5)

        self._create_button(
            search_frame,
            text="Delete Selected",
            command=self.remove_student,
            variant="danger"
        ).pack(side="right")

        self.student_tree = self.create_tree(
            self.student_tab,
            (
                "student_id", "name", "father_name", "class_name",
                "branch", "academic_year", "mobile", "address"
            ),
            (
                "Roll Number", "Student Name", "Father's Name",
                "Class / Course", "Branch", "Year", "Mobile", "Address"
            )
        )
        self.student_tree.bind(
            "<<TreeviewSelect>>",
            self.select_student
        )

    def register_student(self):

        if self._selected_student_roll_number is not None:
            messagebox.showwarning(
                "Student Selected",
                "Clear the selected profile before registering a new student."
            )
            return

        roll_number = self.student_roll_number.get().strip()
        name = self.student_name.get().strip()
        father_name = self.student_father_name.get().strip()
        class_name = self.student_class.get().strip()
        branch = self.student_branch.get().strip()
        academic_year = self.student_year.get().strip()
        mobile = self.student_mobile.get().strip()
        address = self.student_address.get("1.0", "end-1c").strip()

        if not self._is_valid_roll_number(roll_number):
            messagebox.showerror(
                "Error",
                "Roll number must contain 1–10 digits and be greater than zero."
            )
            return

        if not all((
            name,
            father_name,
            class_name,
            branch,
            academic_year,
            mobile,
            address
        )):
            messagebox.showerror(
                "Error",
                "Complete all student profile fields before registering."
            )
            return

        result = add_student(
            int(roll_number),
            name,
            father_name,
            class_name,
            branch,
            academic_year,
            mobile,
            address
        )
        if result != "Student registered successfully!":
            messagebox.showerror("Registration Failed", result)
            return

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

        self.clear_student_form()

        self.refresh_all()

    def select_student(self, event):

        tree = event.widget
        selected = tree.selection()
        if not selected:
            return

        values = tree.item(selected[0], "values")
        variables = (
            self.student_roll_number,
            self.student_name,
            self.student_father_name,
            self.student_class,
            self.student_branch,
            self.student_year,
            self.student_mobile
        )
        for variable, value in zip(variables, values[:7]):
            variable.set(value)
        self.student_address.delete("1.0", "end")
        self.student_address.insert("1.0", values[7])

        self._selected_student_roll_number = int(values[0])
        self.student_roll_entry.configure(state="readonly")

    def update_selected_student(self):

        if self._selected_student_roll_number is None:
            messagebox.showwarning(
                "No Student Selected",
                "Select a student row before updating a profile."
            )
            return

        values = (
            self.student_name.get().strip(),
            self.student_father_name.get().strip(),
            self.student_class.get().strip(),
            self.student_branch.get().strip(),
            self.student_year.get().strip(),
            self.student_mobile.get().strip(),
            self.student_address.get("1.0", "end-1c").strip()
        )
        if not all(values):
            messagebox.showerror(
                "Error",
                "Complete all student profile fields before updating."
            )
            return

        if not update_student(self._selected_student_roll_number, *values):
            messagebox.showerror(
                "Update Failed",
                "The selected student record could not be found."
            )
            return

        messagebox.showinfo("Success", "Student profile updated.")
        self.clear_student_form()
        self.refresh_all()

    def clear_student_form(self):

        self._selected_student_roll_number = None
        self.student_roll_entry.configure(state="normal")
        for variable in (
            self.student_roll_number,
            self.student_name,
            self.student_father_name,
            self.student_class,
            self.student_branch,
            self.student_year,
            self.student_mobile
        ):
            variable.set("")
        self.student_address.delete("1.0", "end")
        self.student_tree.selection_remove(self.student_tree.selection())

    @staticmethod
    def _is_valid_roll_number(value):

        return (
            value.isascii()
            and value.isdigit()
            and 1 <= len(value) <= 10
            and int(value) > 0
        )

    def refresh_students(self):

        self.fill_tree(
            self.student_tree,
            show_students()
        )

    def show_all_students(self):

        self.clear_student_form()
        self.refresh_students()

    def search_students(self):

        keyword = self.student_search.get().strip()

        self.clear_student_form()
        records = search_student(keyword)
        self.fill_tree(self.student_tree, records)

    def remove_student(self):

        selected = self.student_tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a student first.")
            return

        student_id = self.student_tree.item(
            selected[0], "values"
        )[0]

        if messagebox.askyesno("Confirm", "Delete this student?"):

            if delete_student(student_id):
                messagebox.showinfo("Success", "Student deleted!")
                self.clear_student_form()
            else:
                messagebox.showerror(
                    "Error",
                    "Student has active issued books or was not found."
                )

            self.refresh_all()

    # ISSUE BOOK
    def create_issue_tab(self):

        form = ttk.LabelFrame(
            self.issue_tab,
            text="Issue Book to Student",
            padding=15
        )
        form.pack(fill="x", pady=10)

        self.issue_book_id = tk.StringVar()
        self.issue_roll_number = tk.StringVar()

        ttk.Label(
            form,
            text="Book ID",
            style="Card.TLabel"
        ).pack(side="left")
        ttk.Entry(
            form,
            textvariable=self.issue_book_id,
            width=20
        ).pack(side="left", padx=10)

        ttk.Label(
            form,
            text="Roll Number",
            style="Card.TLabel"
        ).pack(side="left")
        ttk.Entry(
            form,
            textvariable=self.issue_roll_number,
            width=20
        ).pack(side="left", padx=10)

        self._create_button(
            form,
            text="Issue Book",
            command=self.issue_new_book
        ).pack(side="left", padx=10)

        ttk.Label(
            self.issue_tab,
            text="Enter the unique Book ID and the student's 1–10 digit roll number.",
            foreground="#d4af37"
        ).pack(anchor="w", pady=10)

    def issue_new_book(self):

        try:
            book_id = int(self.issue_book_id.get())
            roll_number = self.issue_roll_number.get().strip()
            if not self._is_valid_roll_number(roll_number):
                raise ValueError
            student_id = int(roll_number)

            result = issue_book(book_id, student_id)

            if result == "Book issued successfully!":
                messagebox.showinfo("Success", result)
            else:
                messagebox.showerror("Issue Failed", result)

            self.issue_book_id.set("")
            self.issue_roll_number.set("")

            self.refresh_all()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter a valid Book ID and a roll number of 1–10 digits."
            )

    # RETURN BOOK AND HISTORY
    def create_history_tab(self):

        ttk.Label(
            self.history_tab,
            text="Issued Books and Return History",
            font=("Arial", 14, "bold"),
            background="#101012",
            foreground="#e1bd58"
        ).pack(anchor="w")

        self.history_tree = self.create_tree(
            self.history_tab,
            ("issue_id", "book", "student_id", "student",
             "issue_date", "return_date", "status"),
            ("Issue ID", "Book", "Roll Number", "Student",
             "Issue Date", "Return Date", "Status")
        )

        self._create_button(
            self.history_tab,
            text="Return Selected Book",
            command=self.return_selected_book
        ).pack(anchor="e", pady=10)

    def return_selected_book(self):

        selected = self.history_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Select an issued book first."
            )
            return

        issue_id = self.history_tree.item(
            selected[0], "values"
        )[0]

        result = return_book(issue_id)

        if result == "Book returned successfully!":
            messagebox.showinfo("Success", result)
        else:
            messagebox.showerror("Return Failed", result)

        self.refresh_all()

    def refresh_history(self):

        self.fill_tree(
            self.history_tree,
            show_issued_books()
        )

    def refresh_all(self):

        self.refresh_books()
        self.refresh_students()
        self.refresh_history()


if __name__ == "__main__":

    root = tk.Tk()

    app = LibraryManagementSystem(root)

    root.mainloop()
