import tkinter as tk
from tkinter import  messagebox, ttk
import csv
import os

EXPENSE_FILE = "expense.cvs"

COLOR_1 = "#57564F" #koyu gri
COLOR_2 = "#7A7A73" #acik gri
COLOR_3 = "#DDDAD0" #beyaz grisi
COLOR_3 = "#F8F3CE" #bej

BASE_FONT = ("Ariel", 24)

root = tk.Tk()
root.title("Expense Tracker App")
root.geometry("800x800")
root.config(bg=COLOR_1)


expenses = []

#fonskiyonlar
def load_expenses():
    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                expenses.append(row)
                expense_listbox.insert(tk.END, f"{row[0]} / ${row[1]} / {row[2]}")

def save_expenses():
    with open(EXPENSE_FILE, "w", newline='') as csvfile:
        writer = csv.writer(csvfile)
        for exp in expenses:
            writer.writerow(exp)

def add_expense():
    category = category_var.get()
    amount = amount_entry.get()
    description = description_entry.get()

    if not amount.isdigit() or not category or not description:
        messagebox.showerror("Invalid Input", "Please enter valid expense details.")
        return

    expenses.append([category, amount, description])
    expense_listbox.insert(tk.END, f"{category} / ${amount} / {description}")
    calculate_total()
    clear_inputs()
    save_expenses()

def delete_expense():
    selected = expense_listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please select an expense to delete.")
        return

    index = selected[0]
    del expenses[index]
    expense_listbox.delete(index)
    calculate_total()
    save_expenses()

def clear_inputs():
    category_var.set("Select Category")
    amount_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)

def calculate_total():
    total = sum(float(expenses[1]) for expense in expenses)
    total_label.config(text=f"Total Expense ${total:.2f}")

def clear_all():
    if messagebox.askyesno("Confirm","Are you sure you want to clear all expenses?"):
        expenses.clear()
        expense_listbox.delete(0, tk.END)
        calculate_total()
        save_expenses()


#tkinterlar
title_label = tk.Label(root, text="Expense Tracker", font=BASE_FONT, bg=COLOR_2)
title_label.pack(pady=10)

input_frame = tk.Frame(root, bg=COLOR_2)
input_frame.pack(pady=10)

category_label = tk.Label(input_frame, text="Category", font=BASE_FONT, bg=COLOR_2)
category_label.grid(row=0, column=0, padx=5, pady=5)
category_var = tk.StringVar(value="Select Category")
category_dropdown = ttk.Combobox(input_frame, textvariable=category_var,
                                 values=["Food", "Transport", "Rent", "Utilities","Other"])
category_dropdown.grid(row=0, column=1, padx=5, pady=5)

amount_label = tk.Label(input_frame, text="Amount: ", font=BASE_FONT, bg=COLOR_2)
amount_label.grid(row=1, column=0, padx=5, pady=5)
amount_entry = tk.Entry(input_frame, font=("Ariel", 12))
amount_entry.grid(row=1, column=1,pady=5, padx=5)

description_label = tk.Label(input_frame, text="Description", font=BASE_FONT, bg=COLOR_2)
description_label.grid(row=2, column=0, padx=5, pady=5)
description_entry = tk.Entry(input_frame, font=BASE_FONT)
description_entry.grid(row=2, column=0, pady=5, padx=5)

btn_frame = tk.Frame(root,bg=COLOR_2)
btn_frame.pack(pady=10)

add_btn = tk.Button(btn_frame, text="Add Expense", command=add_expense, bg="green", fg="black")
add_btn.grid(row=0, column=0, padx=5 ,pady=5)

delete_btn = tk.Button(btn_frame, text="Delete Expense", command=delete_expense, bg="red", fg="black")
delete_btn.grid(row=0, column=1, pady=5, padx=5)

clear_btn = tk.Button(btn_frame,text="Clear All", command=clear_all, bg=COLOR_3, fg="black")
clear_btn.grid(row=0, column=2, padx=5, pady=5)

frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

expense_listbox = tk.Listbox(frame, width=50, height=15, yscrollcommand=scrollbar.set, font=BASE_FONT)
expense_listbox.pack()

scrollbar.config(command=expense_listbox.yview)

total_label = tk.Label(root, text="Total Expenses: $0.00", font=BASE_FONT, bg=COLOR_2)
total_label.pack(pady=10)

load_expenses()
calculate_total()

exit_btn = tk.Button(root, text="EXIT", command=root.destroy, bg="red", fg="black")
exit_btn.pack(pady=10)

root.mainloop()