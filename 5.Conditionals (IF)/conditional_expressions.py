#conditional expression = A one-line shortdut for if-else statement (ternary operator)
# Print and assifgn one of two balues based on a condition.
# X if condition else Y

num = 7 
a = 6
b = 7 
age = 17
temperature = 20
user_role = "Admin"

# print ("Positive" if num >= 0 else "Negative")
#print("Even" if num % 2 == 0 else "Odd")
# max_num = a if a > b else b
# min_num = a if a < b else b
# status = "Adult" if age >=18 else "Kid"
# weather = "hot" if temperature > 20 else "Cold"
access_level = "Full Access" if user_role == "Admin" else "No Access"


print (access_level)
