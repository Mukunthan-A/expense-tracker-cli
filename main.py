from expense import Expense
from expense_tracker import ExpenseManager
from file_handler import FileHandler

def menu():
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total")
    print("5. Exit")


def main():

    manager = ExpenseManager()
    handler = FileHandler()
    data_file = "expenses.json"

    # Automatically load existing expenses on startup
    print("Loading data...")
    manager.expenses = handler.load(data_file)
    print(f"Loaded {len(manager.get_all_expenses())} expenses.")


    while True:

        menu()

        choice = input("Choice: ")

        if choice == "1":
            print("\n--- Add New Expense ---")
            try:
                # Gather inputs and convert types appropriately
                expense_id = int(input("Enter unique ID (Integer): "))
                
                # Check for duplicate IDs to prevent bugs
                if manager.find_expense(expense_id) is not None:
                    print("Error: An expense with this ID already exists!")
                    continue
                    
                amount = float(input("Enter amount ($): "))
                category = input("Enter category (e.g., Food, Transport): ").strip()
                description = input("Enter description: ").strip()
                date = input("Enter date (YYYY-MM-DD): ").strip()

                # Create the Expense object and pass it to the manager
                new_expense = Expense(
                    id=expense_id, 
                    amount=amount, 
                    category=category, 
                    description=description, 
                    date=date
                )
                manager.add_expense(new_expense)
                print("Expense added successfully!")
                
            except ValueError:
                print("Invalid input style! ID must be an integer and amount must be a number.")


        elif choice == "2":
            print("\n--- All Expenses ---")
            expenses = manager.get_all_expenses()
            if not expenses:
                print("No expenses recorded yet.")
            else:
                for exp in expenses:
                    # Relies on the custom __str__ method implemented inside your Expense class
                    print(exp)

        elif choice == "3":
            print("\n--- Delete Expense ---")
            try:
                del_id = int(input("Enter the ID of the expense to delete: "))
                if manager.delete_expense(del_id):
                    print(f"Expense #{del_id} successfully deleted and logged.")
                else:
                    print(f"Error: Expense with ID #{del_id} not found.")
            except ValueError:
                print("Invalid input! Please enter a numeric ID.")


        elif choice == "4":
            print("\n--- Financial Summary ---")
            total = manager.total_expenses()
            print(f"Total spent across all categories: ${total:.2f}")

        elif choice == "5":
            print("\nSaving your expenses...")
            handler.save(data_file, manager.get_all_expenses())
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice! Please select an option from 1 to 5.")


if __name__ == "__main__":
    main()