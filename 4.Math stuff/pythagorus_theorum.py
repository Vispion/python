# Exercise 2 [Pythogorus Theorum]

import math

perpendicular = float(input("Enter the length of the Perpendicular: "))

base = float(input("Enter the lengtth of the Base: "))

x = math.sqrt(pow(perpendicular, 2) + pow (base, 2))

print (f"The length of the Hypotenuse is {round(x, 2)}")