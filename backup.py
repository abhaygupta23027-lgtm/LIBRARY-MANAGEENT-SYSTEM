
import sqlite3
import os
import shutil

database = "library.db"
backup = "library_backup.db"

if os.path.exists(database):

    shutil.copy2(database, backup)

    print("Database backup created successfully!")

else:

    print("library.db not found!")
