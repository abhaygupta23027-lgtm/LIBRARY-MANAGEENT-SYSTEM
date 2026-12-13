
import tkinter as tk
from tkinter import ttk, messagebox

from database import create_tables
from books import (
    add_book, show_books, search_book,
    update_book, delete_book
)
from students import (
    add_student, show_students, search_student,
    delete_student
)
from issue_return import issue_book, return_book, show_issued_books


class LibraryManagementSystem:

    def __init__(self, root):

        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1050x700")
        self.root.configure(bg="#f0f2f5")

        create_tables()

        heading = tk.Label(
            root,
            text="LIBRARY MANAGEMENT SYSTEM",
            font=("Arial", 22, "bold"),
            bg="#263b55",
            fg="white",
            pady=15
        )
        heading.pack(fill="x")

        self.tabs = ttk.Notebook(root)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=12)

        self.book_tab = ttk.Frame(self.tabs, padding=10)
        self.student_tab = ttk.Frame(self.tabs, padding=10)
        self.issue_tab = ttk.Frame(self.tabs, padding=10)
        self.history_tab = ttk.Frame(self.tabs, padding=10)

        self.tabs.add(self.book_tab, text="Books")
        self.tabs.add(self.student_tab, text="Students")
        self.tabs.add(self.issue_tab, text="Issue Book")
        self.tabs.add(self.history_tab, text="Return / History")

        self.create_book_tab()
        self.create_student_tab()
        self.create_issue_tab()
        self.create_history_tab()

        self.refresh_all()

    # Create table
    def create_tree(self, parent, columns, headings):

        tree = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            height=12
        )

        for col, heading in zip(columns, headings):
            tree.heading(col, text=heading)
            tree.column(col, width=140, anchor="center")

        tree.pack(fill="both", expand=True, pady=10)

        return tree

    # Display records
    def fill_tree(self, tree, records):

        for item in tree.get_children():
            tree.delete(item)

        for record in records:
            tree.insert("", "end", values=record)

    # BOOK MANAGEMENT
    def create_book_tab(self):

        form = ttk.LabelFrame(
            self.book_tab,
            text="Add / Update Book",
            padding=10
        )
        form.pack(fill="x")

        self.book_id = tk.StringVar()
        self.book_title = tk.StringVar()
        self.book_author = tk.StringVar()
        self.book_quantity = tk.StringVar()

        fields = [
            ("Book ID (for update)", self.book_id),
            ("Title", self.book_title),
            ("Author", self.book_author),
            ("Quantity", self.book_quantity)
        ]

        for label, variable in fields:
            ttk.Label(form, text=label).pack(side="left", padx=4)
            ttk.Entry(
                form,
                textvariable=variable,
                width=16
            ).pack(side="left", padx=4)

        ttk.Button(
            form,
            text="Add Book",
            command=self.add_new_book
        ).pack(side="left", padx=4)

        ttk.Button(
            form,
            text="Update Book",
            command=self.update_existing_book
        ).pack(side="left", padx=4)

        search_frame = ttk.Frame(self.book_tab)
        search_frame.pack(fill="x", pady=10)

        self.book_search = tk.StringVar()

        ttk.Entry(
            search_frame,
            textvariable=self.book_search,
            width=30
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Search",
            command=self.search_books
        ).pack(side="left")

        ttk.Button(
            search_frame,
            text="Show All",
            command=self.refresh_books
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Delete Selected",
            command=self.remove_book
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

        selected = self.book_tree.selection()

        if selected:
            values = self.book_tree.item(selected[0], "values")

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
            text="Register Student",
            padding=10
        )
        form.pack(fill="x")

        self.student_name = tk.StringVar()
        self.student_class = tk.StringVar()

        ttk.Label(form, text="Student Name").pack(side="left")
        ttk.Entry(
            form,
            textvariable=self.student_name
        ).pack(side="left", padx=8)

        ttk.Label(form, text="Class / Course").pack(side="left")
        ttk.Entry(
            form,
            textvariable=self.student_class
        ).pack(side="left", padx=8)

        ttk.Button(
            form,
            text="Register",
            command=self.register_student
        ).pack(side="left", padx=5)

        search_frame = ttk.Frame(self.student_tab)
        search_frame.pack(fill="x", pady=10)

        self.student_search = tk.StringVar()

        ttk.Entry(
            search_frame,
            textvariable=self.student_search,
            width=30
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Search Student",
            command=self.search_students
        ).pack(side="left")

        ttk.Button(
            search_frame,
            text="Show All",
            command=self.refresh_students
        ).pack(side="left", padx=5)

        ttk.Button(
            search_frame,
            text="Delete Selected",
            command=self.remove_student
        ).pack(side="right")

        self.student_tree = self.create_tree(
            self.student_tab,
            ("id", "name", "class"),
            ("Student ID", "Name", "Class / Course")
        )

    def register_student(self):

        name = self.student_name.get().strip()
        class_name = self.student_class.get().strip()

        if not name or not class_name:
            messagebox.showerror(
                "Error",
                "Enter student name and class."
            )
            return

        add_student(name, class_name)

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

        self.student_name.set("")
        self.student_class.set("")

        self.refresh_students()

    def refresh_students(self):

        self.fill_tree(
            self.student_tree,
            show_students()
        )

    def search_students(self):

        keyword = self.student_search.get().strip()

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
        self.issue_student_id = tk.StringVar()

        ttk.Label(form, text="Book ID").pack(side="left")
        ttk.Entry(
            form,
            textvariable=self.issue_book_id,
            width=20
        ).pack(side="left", padx=10)

        ttk.Label(form, text="Student ID").pack(side="left")
        ttk.Entry(
            form,
            textvariable=self.issue_student_id,
            width=20
        ).pack(side="left", padx=10)

        ttk.Button(
            form,
            text="Issue Book",
            command=self.issue_new_book
        ).pack(side="left", padx=10)

        ttk.Label(
            self.issue_tab,
            text="Instructions: Enter Book ID and Student ID from their respective tabs.",
            foreground="blue"
        ).pack(anchor="w", pady=10)

    def issue_new_book(self):

        try:
            book_id = int(self.issue_book_id.get())
            student_id = int(self.issue_student_id.get())

            result = issue_book(book_id, student_id)

            if result == "Book issued successfully!":
                messagebox.showinfo("Success", result)
            else:
                messagebox.showerror("Issue Failed", result)

            self.issue_book_id.set("")
            self.issue_student_id.set("")

            self.refresh_all()

        except ValueError:
            messagebox.showerror(
                "Error",
                "Enter valid numeric Book ID and Student ID."
            )

    # RETURN BOOK AND HISTORY
    def create_history_tab(self):

        ttk.Label(
            self.history_tab,
            text="Issued Books and Return History",
            font=("Arial", 14, "bold")
        ).pack(anchor="w")

        self.history_tree = self.create_tree(
            self.history_tab,
            ("issue_id", "book", "student",
             "issue_date", "return_date", "status"),
            ("Issue ID", "Book", "Student",
             "Issue Date", "Return Date", "Status")
        )

        ttk.Button(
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
