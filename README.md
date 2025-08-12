 # Café Management System

A simple **Tkinter-based Café Management System** with two main applications:

* Customer App (`cafe_app.py`)** – For placing orders, applying discounts, and generating receipts.
* Admin Panel (`admin.py`)** – For adding, editing, and deleting menu items.

📂 Project Structure
├── admin.py        # Admin panel to manage menu items
├── cafe_app.py     # Main application for customers
├── menu_data.py    # Stores menu items and prices

 ✨ Features
 Customer App (`cafe_app.py`)

* Browse café menu with scrollable list.
* Increase or decrease quantity for each item.
* Add all selected items to the order at once.
* View **Order Summary** in real-time.
* Apply percentage-based discounts.
* Generate a detailed receipt with subtotals, discounts, and final total.
* Clear order and start fresh.

 Admin Panel (`admin.py`)

* View the current café menu.
* Add new items with prices.
* Edit prices of existing items.
* Delete items from the menu.
* Changes are **saved directly** to `menu_data.py`.

 🛠 Requirements

* **Python 3.x**
* **Tkinter** (comes pre-installed with most Python distributions)

▶️ How to Run

1. **Clone or download** the project.
2. Ensure you have Python 3 installed.
3. Run the **Customer App**:

   ```bash
   python cafe_app.py
   ```
4. Run the **Admin Panel**:

   ```bash
   python admin.py
   ```

📌 Notes

* All menu changes in the admin panel are stored in `menu_data.py` and will reflect in the customer app immediately.
* Prices are stored in INR.
* No database is required; data is stored in Python dictionaries.

 📜 License

This project is free to use and modify for educational or personal purposes.
