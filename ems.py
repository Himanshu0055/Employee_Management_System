from customtkinter import *
from PIL import Image
from tkinter import ttk, messagebox
import database
import os

# ================= THEME =================
set_appearance_mode("dark")
set_default_color_theme("blue")

# ================= PATH =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BG_PATH = os.path.join(BASE_DIR, "bg.jpg")

# ================= FUNCTIONS =================

def delete_all():
    if messagebox.askyesno("Confirm", "Delete all employee records?"):
        database.deleteall_records()
        treeview_data()

def show_all():
    treeview_data()
    searchEntry.delete(0, END)
    searchBox.set("Search By")

def search_employee():
    if searchEntry.get() == "":
        messagebox.showerror("Error", "Enter value to search")
    elif searchBox.get() == "Search By":
        messagebox.showerror("Error", "Select search option")
    else:
        tree.delete(*tree.get_children())
        for emp in database.search(searchBox.get(), searchEntry.get()):
            tree.insert("", END, values=emp)

def add_employee():
    if not all([idEntry.get(), nameEntry.get(), phoneEntry.get(), salaryEntry.get()]):
        messagebox.showerror("Error", "All fields are required")
    elif not idEntry.get().startswith("EMP"):
        messagebox.showerror("Error", "ID must start with EMP (EMP1)")
    elif database.id_exists(idEntry.get()):
        messagebox.showerror("Error", "Employee ID already exists")
    else:
        database.insert(
            idEntry.get(),
            nameEntry.get(),
            phoneEntry.get(),
            roleBox.get(),
            genderBox.get(),
            salaryEntry.get()
        )
        treeview_data()
        clear()
        messagebox.showinfo("Success", "Employee added")

def update_employee():
    if not tree.selection():
        messagebox.showerror("Error", "Select employee to update")
        return
    database.update(
        idEntry.get(),
        nameEntry.get(),
        phoneEntry.get(),
        roleBox.get(),
        genderBox.get(),
        salaryEntry.get()
    )
    treeview_data()
    clear()
    messagebox.showinfo("Success", "Employee updated")

def delete_employee():
    if not tree.selection():
        messagebox.showerror("Error", "Select employee to delete")
        return
    database.delete(idEntry.get())
    treeview_data()
    clear()
    messagebox.showinfo("Success", "Employee deleted")

def selection(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        clear()
        idEntry.insert(0, values[0])
        nameEntry.insert(0, values[1])
        phoneEntry.insert(0, values[2])
        roleBox.set(values[3])
        genderBox.set(values[4])
        salaryEntry.insert(0, values[5])

def clear(remove=False):
    if remove:
        tree.selection_remove(tree.selection())
    idEntry.delete(0, END)
    nameEntry.delete(0, END)
    phoneEntry.delete(0, END)
    salaryEntry.delete(0, END)
    roleBox.set("Web Developer")
    genderBox.set("Male")

def treeview_data():
    tree.delete(*tree.get_children())
    for emp in database.fetch_employees():
        tree.insert("", END, values=emp)

# ================= WINDOW =================

window = CTk()
window.geometry("980x620+100+80")
window.title("Employee Management System")
window.resizable(False, False)
window.configure(fg_color="#0F172A")

# ================= HEADER =================

header_img = CTkImage(Image.open(BG_PATH), size=(980,160))
CTkLabel(window, image=header_img, text="").grid(row=0, column=0, columnspan=2)

titleLabel = CTkLabel(
    window,
    text="Employee Management System",
    font=("Segoe UI", 26, "bold"),
    text_color="#E5E7EB"
)
titleLabel.place(x=20, y=60)

# ================= LEFT CARD =================

leftFrame = CTkFrame(
    window,
    fg_color="#020617",
    corner_radius=20,
    border_width=1,
    border_color="#1E293B"
)
leftFrame.grid(row=1, column=0, padx=15, pady=10)

labels = ["ID", "Name", "Phone", "Role", "Gender", "Salary"]
for i, text in enumerate(labels):
    CTkLabel(
        leftFrame,
        text=text,
        font=("Segoe UI", 15, "bold"),
        text_color="#CBD5F5"
    ).grid(row=i, column=0, padx=20, pady=12, sticky="w")

entry_style = dict(
    width=200,
    height=35,
    corner_radius=12,
    font=("Segoe UI", 14),
    fg_color="#020617",
    border_color="#334155"
)

idEntry = CTkEntry(leftFrame, **entry_style)
nameEntry = CTkEntry(leftFrame, **entry_style)
phoneEntry = CTkEntry(leftFrame, **entry_style)
salaryEntry = CTkEntry(leftFrame, **entry_style)

idEntry.grid(row=0, column=1)
nameEntry.grid(row=1, column=1)
phoneEntry.grid(row=2, column=1)

roleBox = CTkComboBox(
    leftFrame,
    values=[
        "Web Developer", "Cloud Architect", "DevOps Engineer",
        "Network Engineer", "Data Scientist", "Business Analyst",
        "IT Consultant", "UX/UI Designer"
    ],
    state="readonly",
    width=200,
    height=35,
    font=("Segoe UI", 14),
    corner_radius=12
)
roleBox.grid(row=3, column=1)
roleBox.set("Web Developer")

genderBox = CTkComboBox(
    leftFrame,
    values=["Male", "Female"],
    state="readonly",
    width=200,
    height=35,
    font=("Segoe UI", 14),
    corner_radius=12
)
genderBox.grid(row=4, column=1)
genderBox.set("Male")

salaryEntry.grid(row=5, column=1)

# ================= RIGHT CARD =================

rightFrame = CTkFrame(
    window,
    fg_color="#020617",
    corner_radius=20,
    border_width=1,
    border_color="#1E293B"
)
rightFrame.grid(row=1, column=1, padx=15, pady=10)

searchBox = CTkComboBox(
    rightFrame,
    values=["Id", "Name", "Phone", "Role", "Gender", "Salary"],
    state="readonly",
    width=150
)
searchBox.grid(row=0, column=0, padx=5)
searchBox.set("Search By")

searchEntry = CTkEntry(rightFrame, width=180)
searchEntry.grid(row=0, column=1, padx=5)

CTkButton(rightFrame, text="Search", command=search_employee).grid(row=0, column=2, padx=5)
CTkButton(rightFrame, text="Show All", command=show_all).grid(row=0, column=3, padx=5)

tree = ttk.Treeview(rightFrame, height=13, show="headings")
tree.grid(row=1, column=0, columnspan=4, pady=10)

tree["columns"] = ("Id", "Name", "Phone", "Role", "Gender", "Salary")
for col in tree["columns"]:
    tree.heading(col, text=col)
    tree.column(col, width=135)

style = ttk.Style()
style.theme_use("default")
style.configure(
    "Treeview",
    background="#020617",
    foreground="white",
    rowheight=30,
    fieldbackground="#020617",
    font=("Segoe UI", 13)
)
style.configure(
    "Treeview.Heading",
    background="#020617",
    foreground="#38BDF8",
    font=("Segoe UI", 14, "bold")
)
style.map("Treeview", background=[("selected", "#2563EB")])

scrollbar = ttk.Scrollbar(rightFrame, orient=VERTICAL, command=tree.yview)
scrollbar.grid(row=1, column=4, sticky="ns")
tree.config(yscrollcommand=scrollbar.set)

# ================= BUTTON BAR =================

buttonFrame = CTkFrame(window, fg_color="#0F172A")
buttonFrame.grid(row=2, column=0, columnspan=2, pady=12)

btn_style = dict(
    height=40,
    width=160,
    corner_radius=20,
    font=("Segoe UI", 14, "bold"),
    fg_color="#2563EB",
    hover_color="#1D4ED8"
)

CTkButton(buttonFrame, text="New", command=lambda: clear(True), **btn_style).grid(row=0, column=0, padx=6)
CTkButton(buttonFrame, text="Add", command=add_employee, **btn_style).grid(row=0, column=1, padx=6)
CTkButton(buttonFrame, text="Update", command=update_employee, **btn_style).grid(row=0, column=2, padx=6)
CTkButton(buttonFrame, text="Delete", command=delete_employee, **btn_style).grid(row=0, column=3, padx=6)
CTkButton(buttonFrame, text="Delete All", command=delete_all, **btn_style).grid(row=0, column=4, padx=6)

# ================= START =================
treeview_data()
window.bind("<ButtonRelease>", selection)
window.mainloop()