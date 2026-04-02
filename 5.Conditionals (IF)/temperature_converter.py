temperature = float(input("What's the numeric value of the temperature?: "))
unit_current = str(input("What is its unit? (C/F): "))
unit_to_convert = str(input("Which unit do you want it to be converted into(C/F)?: "))

if unit_current == unit_to_convert:
    print("You already have the answer....")
elif unit_to_convert == "F":
    a= (temperature * 9)/5 + 32
    print (f"The temperature is {round(a, 2)}{unit_to_convert}!")
elif unit_to_convert == "C":
    b= (temperature - 32) * 5/9
    print (f"The temperature is {round(b, 2)} {unit_to_convert}!")
else:
    print("IDK :(")