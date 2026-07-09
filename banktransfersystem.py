accountno = int(input("Enter your account number: "))

balance = 50000

if accountno == 123456789012:

    pin = int(input("Enter your PIN: "))

    if pin == 4567:

        print("Current Balance:", balance)

        tamount = int(input("Enter transfer amount: "))

        if tamount > balance:
            print("Insufficient Balance")

        elif tamount < 100:
            print("Minimum transfer amount is ₹100")

        elif tamount > 25000:
            print("Daily transfer limit exceeded")

        else:
            balance = balance - tamount
            print("Transfer Successful")
            print("Remaining Balance:", balance)

    else:
        print("Invalid PIN")

else:
    print("Invalid Account Number")