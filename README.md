# Library Management System

A Python/Tkinter library app backed by SQLite. It manages books, students, loans,
and returns.

## Student records

Each student uses a unique numeric roll number of 1–10 digits as their student
ID. Profiles include the student's name, father's name, class/course, branch,
academic year, mobile number, and address. Existing student IDs are retained
when the database adds the new profile fields. Select an existing row to update
its profile details.

Book IDs are generated automatically and are unique.

## Run

Run `python main.py` from this folder. The database is stored in `library.db`.
