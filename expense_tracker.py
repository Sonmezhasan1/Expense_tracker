from expense_filing_system import load_expenses, save_expenses #load file

expenses = load_expenses()

def add_expense(): # add expense
    description = input("Enter description of expense: ")
    amount = float(input("Enter amount: "))
    date = input("Enter date (YYYY-MM-DD): ")
    print("You added:", description, "for", amount, "on", date)
    expenses.append([description, amount, date])
    save_expenses(expenses)

def update_expense(): #update expense
    if len(expenses) == 0:
        print("No expenses to update.")
        return

    print("Current expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp[0]} - {exp[1]}€ - {exp[2]}")

    while True:
        choice = input("Enter the number of the expense you want to update (or 0 to cancel): ")
        try:
            number = int(choice)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if number == 0:
            print("Going back to main menu...")
            return

        if 1 <= number <= len(expenses):
            index = number - 1
            break
        else:
            print("Invalid number. Please choose between 1 and", len(expenses))

    while True:
        print("\n1. Change description")
        print("2. Change amount")
        print("3. Change date")
        print("4. Change all three")
        print("5. Cancel / go back")

        choice2 = input("Your choice: ")
        try:
            user_choice = int(choice2)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if user_choice == 1:
            new_description = input("Enter the new description: ")
            expenses[index][0] = new_description
            print("Description updated:", expenses[index])
            save_expenses(expenses)

        elif user_choice == 2:
            while True:
                new_amount = input("Enter the new amount: ")
                try:
                    expenses[index][1] = float(new_amount)
                    break
                except ValueError:
                    print("Please enter a valid amount (example: 12.50).")
            print("Amount updated:", expenses[index])
            save_expenses(expenses)

        elif user_choice == 3:
            new_date = input("Enter the new date (YYYY-MM-DD): ")
            expenses[index][2] = new_date
            print("Date updated:", expenses[index])
            save_expenses(expenses)

        elif user_choice == 4:
            new_description = input("Enter the new description: ")

            while True:
                new_amount = input("Enter the new amount: ")
                try:
                    new_amount = float(new_amount)
                    break
                except ValueError:
                    print("Please enter a valid amount (example: 12.50).")

            new_date = input("Enter the new date (YYYY-MM-DD): ")
            expenses[index] = [new_description, new_amount, new_date]
            print("Expense updated:", expenses[index])
            save_expenses(expenses)

        elif user_choice == 5:
            print("Going back to main menu...")
            break

        else:
            print("Invalid choice, try again.")

def delete_expense(): # delete expense
    if len(expenses) == 0:
        print("No expenses to delete.")
        return
    print("which expense do you want to delete")
    for i, exp in enumerate(expenses, start = 1):
        print(f"{i}. {exp[0]} - {exp[1]}€")

    try:
        choice = int(input("Enter the number of the expense you want to delete: ")) - 1 
        if 0 <= choice < len(expenses):
            deleted = expenses.pop(choice)
            print("Deleted", deleted)
            save_expenses(expenses)
        else:
            print("invalide input")
    except ValueError: 
        print("please enter a valid number.")


def view_expenses(): # list all expenses
    if len(expenses) == 0:
        print("No expenses have been added.")
        return
    
    for i, exp in enumerate(expenses, start = 1):
        print(f"{i}. {exp[0]} - {exp[1]}€")

while True: # main menu 
    print("1. Add expense")
    print("2. Update expemse")
    print("3. Delete expense")
    print("4. View expenses ")
    print("0. exit programm")
    try: 
        user_choice = int(input("Your choice: "))

        if user_choice == 1: 
            add_expense()
        elif user_choice == 2:
            update_expense()
        elif user_choice == 3: 
            delete_expense()
        elif user_choice == 4:
            view_expenses()
        elif user_choice == 0:
            break
        else:
            print("Invalid choice, try again")
    except ValueError:
        print("please enter a valid number")

