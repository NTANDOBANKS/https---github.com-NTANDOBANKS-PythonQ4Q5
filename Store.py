import sqlite3
from datetime import date

class Store:
    def __init__(self, db_name="london_roots.db"):
        self.db_name = db_name

    # i. addProduct
    def add_product(self, name, price, qty):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Product (product_name, product_price, product_quantity) VALUES (?, ?, ?)", 
                       (name, price, qty))
        conn.commit()
        conn.close()
        print(f"Product '{name}' added successfully.")

    # ii. removeProduct
    def remove_product(self, product_id):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Product WHERE product_id = ?", (product_id,))
        conn.commit()
        conn.close()
        print(f"Product ID {product_id} removed from inventory.")

    # iii. updateProduct
    def update_product(self, product_id, new_price, new_qty):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("UPDATE Product SET product_price = ?, product_quantity = ? WHERE product_id = ?", 
                       (new_price, new_qty, product_id))
        conn.commit()
        conn.close()
        print(f"Product ID {product_id} updated.")

    # iv. displayProducts
    def display_products(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Product")
        products = cursor.fetchall()
        print("\n--- Current Inventory ---")
        for p in products:
            print(f"ID: {p[0]} | Name: {p[1]} | Price: R{p[2]} | Stock: {p[3]}")
        conn.close()

    # v. sellProduct (With Required Validation)
    def sell_product(self, product_id, qty_to_sell):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Validation Check
        cursor.execute("SELECT product_name, product_price, product_quantity FROM Product WHERE product_id = ?", (product_id,))
        product = cursor.fetchone()
        
        if not product:
            print("Error: Product not found.")
        elif product[2] <= 0: # Validation for 0 quantity
            print(f"Error: '{product[0]}' is out of stock.")
        elif product[2] < qty_to_sell: # Validation for insufficient stock
            print(f"Error: Not enough stock. Available: {product[2]}")
        else:
            # Proceed with Sale
            new_qty = product[2] - qty_to_sell
            total_price = product[1] * qty_to_sell
            today = date.today().strftime("%Y-%m-%d")
            
            # Update inventory and record sale
            cursor.execute("UPDATE Product SET product_quantity = ? WHERE product_id = ?", (new_qty, product_id))
            cursor.execute("INSERT INTO Sales (sale_date, product_name, sale_total) VALUES (?, ?, ?)", 
                           (today, product[0], total_price))
            
            conn.commit()
            print(f"Sale Successful! Sold {qty_to_sell}x {product[0]} for R{total_price}")
        
        conn.close()

    # vi. displaySales
    def display_sales(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Sales")
        sales = cursor.fetchall()
        print("\n--- Sales Report ---")
        for s in sales:
            print(f"Sale ID: {s[0]} | Date: {s[1]} | Product: {s[2]} | Total: R{s[3]}")
        conn.close()