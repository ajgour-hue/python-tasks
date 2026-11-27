daily = [200, 150, 0, 400, 50, -1, 300]
total_sales = 0

for day in daily:
    if day == -1:
        break

    if day == 0:
        continue

    elif day > 0:
        total_sales += day
        print("Total sales:", total_sales)
    else:
        print("Loss")

print("Final total:", total_sales)
