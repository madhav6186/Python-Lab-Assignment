balance = 10000
attempts = 0
verified = False

while attempts < 3:
    pin = int(input("Enter PIN: "))

    if pin == 1234:
        verified = True
        break

    attempts += 1
    print("Wrong PIN. Attempts left:", 3 - attempts)

if verified:
    print("PIN verified")

    while True:
        amount = int(input("Enter amount (0 to exit): "))

        if amount == 0:
            break
        elif amount < 0:
            print("Invalid amount")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance = balance - amount
            print("Balance:", balance)

    print("Thank you. Final balance:", balance)
else:
    print("Card blocked after 3 wrong attempts")
