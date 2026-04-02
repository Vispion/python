a = float(input("Enter the First number: "))
b = float(input("Enter the Second number: "))
c= input("Enter the Arithemetic Operator(+ - * /): ")

if c == "+":
    print (f"The answer is {a + b}")

elif c == "-":
    print (f"The answer is {a - b}")

elif c == "*":
    print (f"The answer is {a * b}")

elif c == "/":
    print (f"The answer is {a / b}")

elif c == "":
    print ("Duh.. ")

else:
    print ("Do you think I am BLIND???")
