
balance = 15000

while True:
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Your balance is:", balance)

    elif choice == 2:
        amount = int(input("Enter amount: "))
        balance = balance + amount
        print("Money deposited successfully")
        print("New balance:", balance)

    elif choice == 3:
        amount = int(input("Enter amount: "))

        if amount <= balance:
            balance = balance - amount
            print("Money withdrawn successfully")
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")
