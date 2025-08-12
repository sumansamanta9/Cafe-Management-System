import tkinter as tk
from tkinter import messagebox
import menu_data

menu = menu_data.menu
order = {}
quantity_vars = {}

def increase_quantity(item):
    quantity_vars[item].set(quantity_vars[item].get() + 1)

def decrease_quantity(item):
    if quantity_vars[item].get() > 0:
        quantity_vars[item].set(quantity_vars[item].get() - 1)

def add_all_items():
    added = False
    for item, qty_var in quantity_vars.items():
        qty = qty_var.get()
        if qty > 0:
            order[item] = order.get(item, 0) + qty
            qty_var.set(0)
            added = True

    if added:
        update_order_summary()
        messagebox.showinfo("Success", "Items added successfully.")
    else:
        messagebox.showwarning("No Input", "Please increase quantity for at least one item.")

def update_order_summary():
    order_summary.delete(0, tk.END)
    for item, qty in order.items():
        order_summary.insert(tk.END, f"{item} x {qty}")

def generate_bill():
    if not order:
        messagebox.showwarning("Empty Order", "Please add items to the order.")
        return

    total = 0
    receipt_text = "========== Café Receipt ==========\n"
    for item, qty in order.items():
        price = menu[item]
        subtotal = price * qty
        total += subtotal
        receipt_text += f"{item} - INR {price:<10} x {qty:<2} = INR {subtotal:.2f}\n"

    discount_text = discount_entry.get().strip()
    try:
        discount = float(discount_text) if discount_text else 0
        if discount < 0:
            raise ValueError
        discount_amount = (discount / 100) * total
        final_total = total - discount_amount
        receipt_text += f"\nSubtotal         : INR {total:.2f}"
        receipt_text += f"\nDiscount ({discount:.0f}%)  : -INR {discount_amount:.2f}"
    except ValueError:
        final_total = total
        receipt_text += f"\nTotal            : INR {total:.2f}"

    receipt_text += f"\nFinal Total      : INR {final_total:.2f}"
    receipt_text += "\n\nThank you for your visit!"

    receipt_display.config(state='normal')
    receipt_display.delete(1.0, tk.END)
    receipt_display.insert(tk.END, receipt_text)
    receipt_display.config(state='disabled')

def clear_order():
    global order
    order = {}
    for var in quantity_vars.values():
        var.set(0)
    order_summary.delete(0, tk.END)
    discount_entry.delete(0, tk.END)
    receipt_display.config(state='normal')
    receipt_display.delete(1.0, tk.END)
    receipt_display.config(state='disabled')

# <----- GUI Setup ----->
root = tk.Tk()
root.title("Café Management System")
root.geometry("950x600")
root.resizable(False, False)

# <----- Menu Frame ----->
menu_frame = tk.Frame(root)
menu_frame.pack(side='left', padx=10, pady=10, fill='y')

tk.Label(menu_frame, text="Café Menu", font=("Arial", 16, 'bold')).pack(pady=5)

canvas = tk.Canvas(menu_frame, width=400)
scrollbar = tk.Scrollbar(menu_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# <----- Menu Items with + and - buttons ----->
for item, price in menu.items():
    row = tk.Frame(scrollable_frame)
    row.pack(fill='x', pady=2)

    tk.Label(row, text=f"{item} - INR {price}", width=30, anchor='w').pack(side='left')

    qty_var = tk.IntVar(value=0)
    quantity_vars[item] = qty_var

    tk.Button(row, text='-', width=2, command=lambda i=item: decrease_quantity(i)).pack(side='left')
    tk.Label(row, textvariable=qty_var, width=3, relief='sunken').pack(side='left', padx=2)
    tk.Button(row, text='+', width=2, command=lambda i=item: increase_quantity(i)).pack(side='left')

tk.Button(menu_frame, text="Add All Items", bg="lightblue", font=('Arial', 11), command=add_all_items).pack(pady=10)

# <----- Right Frame ----
right_frame = tk.Frame(root)
right_frame.pack(side='right', fill='both', expand=True, padx=10, pady=10)

tk.Label(right_frame, text="Order Summary", font=("Arial", 14, 'bold')).pack()
order_summary = tk.Listbox(right_frame, height=10, font=('Arial', 11))
order_summary.pack(fill='x', pady=5)

control_frame = tk.Frame(right_frame)
control_frame.pack(pady=5)

tk.Label(control_frame, text="Discount %:", font=('Arial', 11)).grid(row=0, column=0, padx=5, pady=5, sticky='e')
discount_entry = tk.Entry(control_frame, width=5)
discount_entry.grid(row=0, column=1, pady=5)

tk.Button(control_frame, text="Generate Bill", bg="lightgreen", font=('Arial', 11), command=generate_bill).grid(row=0, column=2, padx=10)
tk.Button(control_frame, text="Clear", bg="orange", font=('Arial', 11), command=clear_order).grid(row=0, column=3, padx=10)

tk.Label(right_frame, text="Receipt", font=("Arial", 14, 'bold')).pack(pady=(10, 0))
receipt_display = tk.Text(right_frame, height=15, state='disabled', font=("Courier", 10))
receipt_display.pack(fill='both', expand=True, pady=5)

root.mainloop()
