# shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("Enter the food you would like to buy (q for quit): ")
    if food.lower() == "q":
        break
    else:
        price = input(f"Enter the price of {food} (q for quit): $")
        if price.lower() == "q":
            break
        else:
            foods.append(food)
            prices.append(float(price))

print("----- YOUR CART -----")
for food in foods:
    print(food, end=" ")
for price in prices:
    total += price

print()
print(f"Your total is ${round(total, 2)}")
