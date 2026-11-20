orders = []

while True:
    print("\n1 - Add order amount")
    print("2 - Show orders and totals after discount")
    print("q - Quit")
    choice = input("Choose: ")

    if choice == 'q':
        break

    if choice == '1':
        amount = input("Enter order amount: ")
        if amount.isdigit():
            orders.append(int(amount))
        else:
            print("Error: please enter a valid number.")

    elif choice == '2':
        total = 0
        for amount in orders:
            if amount >= 2000:
                discount = 15
            elif amount >= 1500:
                discount = 10
            elif amount >= 1000:
                discount = 7
            else:
                discount = 0

            final = amount - amount * discount / 100
            total = total + final
            print(amount, "->", discount, "% ->", final)
            print("Total:", total)

    else:
        print("Invalid choice")
        continue