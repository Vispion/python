# Exercise [Calculate area and circumference of a circle]

import math

radius = float(input("Enter the Readius: "))

area = math.pi * pow(radius, 2)

circumference = 2 * math.pi * radius

print (f"The circumference of the circle is {round(circumference, 2)} units")

print (f"The area of the circle is {round(area, 2)} square units")