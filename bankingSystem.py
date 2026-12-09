print("LOGIN")
account_number = input("please enter your account number: ")
pin = input("please enter your PIN: ")
if account_number=="1234567890" and pin=="4321":
    print("Successfully logged in")
    balance=5000
    other = "yes"
    while other == "yes":
        print("-------------------------------")
        print("CHOOSE ANY OPTION")
        print("A. Deposit")
        print("B. Withdraw")
        print("C. View Balance")
        print("-------------------------------")
        option = input("please enter your option").lower()
        if option == "a" or option == "deposit":
            deposit_amount = float(input("Enter the amount"))
            if deposit_amount > 0:
                balance = balance + deposit_amount
                print("Your available balance:", balance)
            else:
                print("Deposit amount must be greater than zero")
                print("------------------------")
        elif option == "b" or option == "withdraw":
            withdraw_amount = float(input("Enter the amount"))
            if withdraw_amount > 0:
                if withdraw_amount <= balance:
                    balance = balance - withdraw_amount
                    print("Your available balance:", balance)
                else:
                    print("Insufficient balance")
                    print("------------------------")
            else:
                print("Withdrawal amount must be greater than zero")
                print("------------------------")
        elif option == "c" or option == "view balance":
            print("Your available balance:", balance)
        else:
            print("Invalid option")
        print("Do you want to perform other operations?")
        print("Yes")
        print("No")
        other = input("enter your option").lower()

    else:
        print("EXIT, Happy banking")
else:
    print("Account number or PIN invalid")
