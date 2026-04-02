num1 = float(input("Enter the First number: "))
num2 = float(input("Enter the Second number: "))
operator = input("Enter the operator(+, -, *): ")

if operator == "+":
    a = num1 + num2
    print(f"The addition of both is {a}")
elif operator =="-":
    b = num1 - num2
    print(f"The subtraction is {b}")
elif operator == "*":
    c = num1 * num2
    print(f"The multiplaction is {c}")
else:
    print("Invalid Input!")