# Python weight Converter

weight = float(input("Enter the number: "))
unit= str(input("Which unit is it in (K/L)?: "))

if unit == "K":
    weight = weight * 2.205
    unit: "Lbs"
    print(f"The weight is {round(weight, 2)} {unit}")

elif unit == "L":
    weight = weight / 2.205
    unit = "Kgs"
    print(f"The weight is {round(weight, 2)} {unit}")

else:
    print(f"{unit} is an invalid unit")

