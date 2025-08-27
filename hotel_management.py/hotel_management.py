import csv
import os


class User:
    def __init__(self, username, password, role):
        self.username = username
        self.password = password
        self.role = role

    def update_profile(self):
        print("\n--- Update Profile ---")
        new_username = input("Enter new username: ").strip()
        new_password = input("Enter new password: ").strip()
        self.username = new_username
        self.password = new_password
        print("Profile updated successfully!\n")

class Admin(User):
    def __init__(self, username, password):
        super().__init__(username, password, "admin")

    def menu(self):
        while True:
            print("\n--- Admin Menu ---")
            print("1. Manage Staff")
            print("2. View Sales")
            print("3. View Feedback")
            print("4. Update Profile")
            print("5. Logout")
            choice = input("Enter choice: ").strip()
            
            if choice == "1":
                Staff.manage_staff()
            elif choice == "2":
                Sales.view_sales()
            elif choice == "3":
                Feedback.view_feedback()
            elif choice == "4":
                self.update_profile()
            elif choice == "5":
                print("Logging out...")
                break
            else:
                print("Invalid choice.")


class Manager(User):
    def __init__(self, username, password):
        super().__init__(username, password, "manager")

    def menu(self):
        while True:
            print("\n--- Manager Menu ---")
            print("1. Manage Customers")
            print("2. Manage Menu")
            print("3. View Ingredients")
            print("4. Update Profile")
            print("5. Logout")
            choice = input("Enter choice: ").strip()

            if choice == "1":
                Customer.manage_customers()
            elif choice == "2":
                Menu.manage_menu()
            elif choice == "3":
                Ingredients.view_ingredients()
            elif choice == "4":
                self.update_profile()
            elif choice == "5":
                print("Logging out...")
                break
            else:
                print("Invalid choice.")



class Chef(User):
    def __init__(self, username, password):
        super().__init__(username, password, "chef")

    def menu(self):
        print("\n--- Chef Menu ---")
        print("Chef functionality not implemented yet.\n")


class Customer(User):
    CUSTOMER_FILE = "customers.csv"

    def __init__(self, username, password):
        super().__init__(username, password, "customer")

    @classmethod
    def manage_customers(cls):
        while True:
            print("\n--- Customer Management ---")
            print("1. Add Customer")
            print("2. Edit Customer")
            print("3. Delete Customer")
            print("4. Go Back")
            choice = input("Enter choice: ").strip()

            if choice == "1":
                cls.add_customer()
            elif choice == "2":
                cls.edit_customer()
            elif choice == "3":
                cls.delete_customer()
            elif choice == "4":
                break
            else:
                print("Invalid choice.")

    @classmethod
    def add_customer(cls):
        name = input("Enter customer name: ").strip()
        with open(cls.CUSTOMER_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name])
        print("Customer added successfully!")

    @classmethod
    def edit_customer(cls):
        name_to_edit = input("Enter customer name to edit: ").strip()
        updated = False
        rows = []
        if os.path.exists(cls.CUSTOMER_FILE):
            with open(cls.CUSTOMER_FILE, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)
            for row in rows:
                if row[0] == name_to_edit:
                    row[0] = input("Enter new name: ").strip()
                    updated = True
                    break
            if updated:
                with open(cls.CUSTOMER_FILE, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerows(rows)
                print("Customer updated successfully!")
            else:
                print("Customer not found.")
        else:
            print("Customer file not found.")

    @classmethod
    def delete_customer(cls):
        name_to_delete = input("Enter customer name to delete: ").strip()
        updated_rows = []
        found = False
        if os.path.exists(cls.CUSTOMER_FILE):
            with open(cls.CUSTOMER_FILE, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] != name_to_delete:
                        updated_rows.append(row)
                    else:
                        found = True
            with open(cls.CUSTOMER_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(updated_rows)
            if found:
                print("Customer deleted successfully!")
            else:
                print("Customer not found.")
        else:
            print("Customer file not found.")



class Staff:
    STAFF_FILE = "staff.csv"

    @classmethod
    def manage_staff(cls):
        while True:
            print("\n--- Staff Management ---")
            print("1. Add Staff")
            print("2. Edit Staff")
            print("3. Delete Staff")
            print("4. Go Back")
            choice = input("Enter choice: ").strip()

            if choice == "1":
                cls.add_staff()
            elif choice == "2":
                cls.edit_staff()
            elif choice == "3":
                cls.delete_staff()
            elif choice == "4":
                break
            else:
                print("Invalid choice.")

    @classmethod
    def add_staff(cls):
        name = input("Enter staff name: ").strip()
        with open(cls.STAFF_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name])
        print("Staff added successfully!")

    @classmethod
    def edit_staff(cls):
        name_to_edit = input("Enter staff name to edit: ").strip()
        updated = False
        rows = []
        if os.path.exists(cls.STAFF_FILE):
            with open(cls.STAFF_FILE, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)
            for row in rows:
                if row[0] == name_to_edit:
                    row[0] = input("Enter new name: ").strip()
                    updated = True
                    break
            if updated:
                with open(cls.STAFF_FILE, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerows(rows)
                print("Staff updated successfully!")
            else:
                print("Staff not found.")
        else:
            print("Staff file not found.")

    @classmethod
    def delete_staff(cls):
        name_to_delete = input("Enter staff name to delete: ").strip()
        updated_rows = []
        found = False
        if os.path.exists(cls.STAFF_FILE):
            with open(cls.STAFF_FILE, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] != name_to_delete:
                        updated_rows.append(row)
                    else:
                        found = True
            with open(cls.STAFF_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(updated_rows)
            if found:
                print("Staff deleted successfully!")
            else:
                print("Staff not found.")
        else:
            print("Staff file not found.")



class Menu:
    MENU_FILE = "menu.csv"

    @classmethod
    def manage_menu(cls):
        while True:
            print("\n--- Menu Management ---")
            print("1. Add Menu Item")
            print("2. Edit Menu Item")
            print("3. Delete Menu Item")
            print("4. Go Back")
            choice = input("Enter choice: ").strip()

            if choice == "1":
                cls.add_item()
            elif choice == "2":
                cls.edit_item()
            elif choice == "3":
                cls.delete_item()
            elif choice == "4":
                break
            else:
                print("Invalid choice.")

    @classmethod
    def add_item(cls):
        item_name = input("Enter item name: ").strip()
        price = input("Enter item price: ").strip()
        with open(cls.MENU_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([item_name, price])
        print("Menu item added successfully!")

    @classmethod
    def edit_item(cls):
        item_to_edit = input("Enter item name to edit: ").strip()
        updated = False
        rows = []
        if os.path.exists(cls.MENU_FILE):
            with open(cls.MENU_FILE, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)
            for row in rows:
                if row[0] == item_to_edit:
                    row[0] = input("Enter new item name: ").strip()
                    row[1] = input("Enter new price: ").strip()
                    updated = True
                    break
            if updated:
                with open(cls.MENU_FILE, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerows(rows)
                print("Menu item updated successfully!")
            else:
                print("Item not found.")
        else:
            print("Menu file not found.")

    @classmethod
    def delete_item(cls):
        item_to_delete = input("Enter item name to delete: ").strip()
        updated_rows = []
        found = False
        if os.path.exists(cls.MENU_FILE):
            with open(cls.MENU_FILE, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row[0] != item_to_delete:
                        updated_rows.append(row)
                    else:
                        found = True
            with open(cls.MENU_FILE, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(updated_rows)
            if found:
                print("Menu item deleted successfully!")
            else:
                print("Item not found.")
        else:
            print("Menu file not found.")


class Ingredients:
    INGREDIENT_FILE = "ingredients.csv"

    @classmethod
    def view_ingredients(cls):
        if os.path.exists(cls.INGREDIENT_FILE):
            print("\n--- Ingredients List ---")
            with open(cls.INGREDIENT_FILE, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    print(", ".join(row))
        else:
            print("Ingredients file not found.")



class Sales:
    SALES_FILE = "sales.csv"

    @classmethod
    def view_sales(cls):
        if os.path.exists(cls.SALES_FILE):
            print("\n--- Sales Records ---")
            with open(cls.SALES_FILE, "r") as file:
                reader = csv.reader(file)
