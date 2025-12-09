from expense_filing_system import load_expenses, save_expenses

expenses = load_expenses()

def add_expense():
    description = input("Enter description of expense: ")
    amount = input("Enter amount: ")
    date = input("Enter date (YYYY-MM-DD): ")
    print("You added:", description, "for", amount, "on", date)
    expenses.append([description, amount, date])
    save_expenses(expenses)

def  update_expense():
    if len(expenses) == 0:
        print("No expenses to update.")
        return
    
    print("Current expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp[0]} - {exp[1]}")
   
    choice = input("Enter the number of the expense you want to update: ")
    index = int(choice) - 1  
    
    while True: 
        print("1. Change description")
        print("2. Change amount")
        print("3. Change date")
        print("4. Change all three")
        print("5. Cancel / go back")
        user_choice = int(input("Your choice: "))

        if user_choice == 1:
            new_description = input("Enter the new description: ")
            expenses[index][0] = new_description  
            print("Description updated:", expenses[index])
            save_expenses(expenses)
        elif user_choice == 2:
            new_amount = input("Enter the new amount: ")
            expenses[index][1] = float(new_amount)  
            print("Amount updated:", expenses[index])
            save_expenses(expenses)
        elif user_choice == 3:
            new_date = input("Enter the new date (YYYY-MM-DD): ")
            expenses[index][2] = new_date
            print("Date updated:", expenses[index])
            save_expenses(expenses)
        elif user_choice == 4:
            new_description = input("Enter the new description: ")
            new_amount = input("Enter the new amount: ")
            new_date = input("Enter the new date (YYYY-MM-DD): ")
            expenses[index] = [new_description, float(new_amount), new_date]
            print("Expense updated:", expenses[index])
            save_expenses(expenses)
        elif user_choice == 5:
            print("Going back to main menu...")
            break


def delete_expense():
    if len(expenses) == 0:
        print("No expenses to update.")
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
        print("please enter a valid number. ")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses to update.")
        return
    
    print(expenses)

def summary_all():
    pass

while True:
    print("1. Add expense")
    print("2. Update expemse")
    print("3. Delete expense")
    print("4. View expenses ")
    print("5. View summary") 
    user_choice = int(input("Your choice: "))

    if user_choice == 1: 
        add_expense()
    elif user_choice == 2:
        update_expense()
    elif user_choice == 3: 
        delete_expense()
    elif user_choice == 4:
        view_expenses()
    elif user_choice == 5: 
        summary_all()
    elif user_choice == 0:
        break
    else:
        print("Invalid choice, try again")


