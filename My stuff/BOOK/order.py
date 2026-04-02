order = input("Enter what you want to order: ")
day = input("Enter the day that you want it to be delivered: ")

print(f"Your order: {order} [Confirmed!]")

if day == "Sunday":
    print("Along with your order, you will get an extra cookie!")
