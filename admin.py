import tkinter as tk
from tkinter import messagebox, simpledialog
import menu_data
import json

menu = menu_data.menu

MENU_FILE = "menu_data.py"

def save_menu_to_file():
    with open(MENU_FILE, "w") as f:
        f.write("menu = {\n")
        for item, price in sorted(menu.items()):
            f.write(f"    {repr(item)}: {price},\n")
        f.write("}\n")

def refresh_menu_display():
    menu_listbox.delete(0, tk.END)
    for item, price in sorted(menu.items()):
        menu_listbox.insert(tk.END, f"{item} - INR {price}")

def add_item():
    item = simpledialog.askstring("New Item", "Enter item name:")
    if not item:
        return
    if item in menu:
        messagebox.showerror("Error", "Item already exists.")
        return
    try:
        price = float(simpledialog.askstring("Price", f"Enter price for {item}:"))
        if price < 0:
            raise ValueError
        menu[item] = int(price)
        save_menu_to_file()
        refresh_menu_display()
        messagebox.showinfo("Success", f"{item} added.")
    except Exception:
        messagebox.showerror("Error", "Invalid price entered.")

def edit_price():
    selection = menu_listbox.curselection()
    if not selection:
        return
    item_line = menu_listbox.get(selection[0])
    item = item_line.split(" - INR")[0]

    try:
        new_price = float(simpledialog.askstring("Edit Price", f"Enter new price for {item}:"))
        if new_price < 0:
            raise ValueError
        menu[item] = int(new_price)
        save_menu_to_file()
        refresh_menu_display()
        messagebox.showinfo("Success", f"Price updated for {item}.")
    except Exception:
        messagebox.showerror("Error", "Invalid price.")

def delete_item():
    selection = menu_listbox.curselection()
    if not selection:
        return
    item_line = menu_listbox.get(selection[0])
    item = item_line.split(" - INR")[0]

    if messagebox.askyesno("Confirm", f"Delete {item}?"):
        del menu[item]
        save_menu_to_file()
        refresh_menu_display()
        messagebox.showinfo("Deleted", f"{item} removed.")

# <----- GUI Setup ----->
root = tk.Tk()
root.title("Café Admin Panel")
root.geometry("400x500")

tk.Label(root, text="Manage Café Menu", font=("Arial", 16, 'bold')).pack(pady=10)

menu_listbox = tk.Listbox(root, font=("Arial", 12))
menu_listbox.pack(fill='both', expand=True, padx=10, pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Add Item", width=12, command=add_item).pack(side='left', padx=5)
tk.Button(btn_frame, text="Edit Price", width=12, command=edit_price).pack(side='left', padx=5)
tk.Button(btn_frame, text="Delete Item", width=12, command=delete_item).pack(side='left', padx=5)

refresh_menu_display()

root.mainloop()

