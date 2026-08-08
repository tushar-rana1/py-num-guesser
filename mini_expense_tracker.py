expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        item = input("Item: ")
        amount = float(input("Amount: "))
        expenses.append((item, amount))

    elif choice == "2":
        for item, amount in expenses:
            print(item, "₹", amount)

    elif choice == "3":
        print("Total: ₹", sum(amount for item, amount in expenses))

    elif choice == "4":
        break

    else:
        print("Invalid choice")