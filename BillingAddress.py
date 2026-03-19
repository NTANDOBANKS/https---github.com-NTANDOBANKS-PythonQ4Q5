import sqlite3
from PersonManager import PersonManager

# Inheriting from the base class
class CustomerManager(PersonManager):

    # 1. Implementation of Insert for Customers
    def insert_person(self, data_tuple):
        """
        Expects: (name, surname, cell, email, billing_address)
        Matches the 'Customer' table structure in your SQLite DB.
        """
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Note the 5 placeholders (?) to include the billing address
        query = """INSERT INTO Customer 
                   (customer_name, customer_surname, customer_cell_number, customer_email, billing_address) 
                   VALUES (?, ?, ?, ?, ?)"""
        
        cursor.execute(query, data_tuple)
        conn.commit()
        conn.close()
        print("Customer added to the London Roots database successfully.")

    # 2. Implementation of Remove for Customers
    def remove_person(self, customer_id):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Customer WHERE customer_id = ?", (customer_id,))
        conn.commit()
        conn.close()
        print(f"Customer with ID {customer_id} has been removed.")

    # 3. Implementation of Display All for Customers
    def display_all(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Customer")
        customers = cursor.fetchall()
        
        print("\n--- London Roots Customer Database ---")
        for cust in customers:
            # Displaying ID, Names, and their Address
            print(f"ID: {cust[0]} | Name: {cust[1]} {cust[2]} | Address: {cust[5]}")
        conn.close()