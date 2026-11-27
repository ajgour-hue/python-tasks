orders = [1200, 2500, 800, 1750, 3000]

total_revenue = 0
discount_count = 0

for order_amount in orders:
    if order_amount>=2000:
        discount = order_amount*(15/100)
        discount_count += 1
        final_amount = order_amount - discount
        total_revenue += final_amount
        print(f"order_amount {order_amount} -> discount% {discount} -> final_amount {final_amount}")    

    elif order_amount>=1500 and order_amount<2000:
        discount = order_amount*(10/100)
        discount_count += 1
        final_amount = order_amount - discount
        total_revenue += final_amount
        print(f"order_amount {order_amount} -> discount% {discount} -> final_amount {final_amount}")    
        

    elif order_amount >= 1000:
        discount = order_amount * 7 / 100
        discount_count += 1
        final_amount = order_amount - discount
        total_revenue += final_amount
        print(f"order_amount {order_amount} -> discount% {discount} -> final_amount {final_amount}")    

    else:
        discount = 0
        final_amount = order_amount - discount
        total_revenue += final_amount
        print(f"order_amount {order_amount} -> discount% {discount} -> final_amount {final_amount}")    

print(f"Orders with discount : {discount_count}")
print(f"Total revenue after discount : {total_revenue}")