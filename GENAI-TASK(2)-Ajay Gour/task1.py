text = input("Enter order amount: ")

if text.isdigit():
    order_amount = int(text)

    if order_amount >= 2000:
        discount = order_amount * 15 / 100
    elif order_amount >= 1500:
        discount = order_amount * 10 / 100
    elif order_amount >= 1000:
        discount = order_amount * 7 / 100
    else:
        discount = 0

    subtotal = order_amount - discount
    tax = subtotal * 5 / 100
    final_total = subtotal + tax

    print("Discount:", discount)
    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Final total:", final_total)
else:
    print("Error: please enter a valid number.")