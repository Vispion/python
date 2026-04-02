# if = Execute the code (whole or part of it) only IF a specefic condition is satisfied.
# Else = Execute something else.

age = int(input("Enter your age: "))

if age >= 100:
    print ("You are an old chap.....")

elif age >= 18:
    print ("You are eligible to sign up for a credit card!")

elif age < 0:
    print ("You haven't been born yet!")

else: 
    print ("Wait till you are 18 :)")