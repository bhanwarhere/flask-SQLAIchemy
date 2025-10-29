import tkinter as tk
from tkinter import messagebox
import sqlite3

# Connect to database
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year TEXT,
    department TEXT,
    phone TEXT
)
""")
conn.commit()

# Functions
def add_book():
    title = title_entry.get()
    author = author_entry.get()
    year = year_entry.get()
    department = dept_entry.get()
    phone = phone_entry.get()

    if title == "" or author == "":
        messagebox.showwarning("Input Error", "Please fill all fields!")
        return
    cursor.execute("INSERT INTO books (title, author, year, department, phone) VALUES (?, ?, ?, ?, ?)",
                   (title, author, year, department, phone))
    conn.commit()
    clear_fields()
    show_books()

def show_books():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

def delete_book():
    try:
        selected_item = listbox.get(listbox.curselection())
        confirm = messagebox.askyesno("Confirm Delete", f"Delete '{selected_item[1]}'?")
        if confirm:
            cursor.execute("DELETE FROM books WHERE id=?", (selected_item[0],))
            conn.commit()
            show_books()
    except:
        messagebox.showwarning("Select Error", "Please select a book to delete")

def search_book():
    name = search_entry.get()
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM books WHERE title LIKE ?", ('%' + name + '%',))
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

def clear_fields():
    title_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    dept_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

# GUI Setup
root = tk.Tk()
root.title("📚 Book Management App")

# Labels
tk.Label(root, text="Title").grid(row=0, column=0)
tk.Label(root, text="Author").grid(row=1, column=0)
tk.Label(root, text="Year").grid(row=2, column=0)
tk.Label(root, text="Department").grid(row=3, column=0)
tk.Label(root, text="Phone").grid(row=4, column=0)

# Entry Fields
title_entry = tk.Entry(root)
author_entry = tk.Entry(root)
year_entry = tk.Entry(root)
dept_entry = tk.Entry(root)
phone_entry = tk.Entry(root)

title_entry.grid(row=0, column=1)
author_entry.grid(row=1, column=1)
year_entry.grid(row=2, column=1)
dept_entry.grid(row=3, column=1)
phone_entry.grid(row=4, column=1)

# Buttons
tk.Button(root, text="Add Book", command=add_book).grid(row=5, column=0)
tk.Button(root, text="Delete Book", command=delete_book).grid(row=5, column=1)
tk.Button(root, text="Show All", command=show_books).grid(row=5, column=2)

# Search
tk.Label(root, text="Search by Title:").grid(row=6, column=0)
search_entry = tk.Entry(root)
search_entry.grid(row=6, column=1)
tk.Button(root, text="Search", command=search_book).grid(row=6, column=2)

# Listbox
listbox = tk.Listbox(root, width=80)
listbox.grid(row=7, column=0, columnspan=3)

show_books()
root.mainloop()