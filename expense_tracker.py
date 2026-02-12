def menu():
    while True:
        print("1.add expense")
        print("2.view expense")
        print("3.total_expenses")
        print("4.exit")

        choice=input("enter choice 1,2,3,4")
        if choice == "1":
            expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("exiting,Thank you for choosing us")
            break
expenses=[]
def expense():
    date=input("enter the date of spending in DD/MM/YY:")
    category=input("enter the expense category:")
    try:
        amount=float(input("enter amount:"))
    except ValueError:
        print("Invalid Amount")
        return
    description=input("about expense:")

    Expense={
            "date":date,
             "category":category,
             "amount":amount,
             "description":description
             }
    print(Expense)
    expenses.append(Expense)
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    for exp in expenses:
        print(exp)

def total_expense():
    total=0
    for exp in expenses:
        total += exp["amount"]
    print("total spending:",total)    
menu()