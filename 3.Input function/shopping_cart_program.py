# Exercise 2 Shopping cart program

item = str(input("What item would you like to buy?: "))
price = float(input("Whats is the Price?: "))
quantity = int(input("How many items would you like to but?: "))
total_price = price*quantity

print(f"Your total price is ${total_price}")