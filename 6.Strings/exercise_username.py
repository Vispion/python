# validate user input exercise
#1. Username is no more than 12 characters
#2. Username must not contain spaces
# User name must not contain digits

username = input("Enter your Username: ")

username_length = len(username)
username_space = username.find(" ")
username_isdigit = username.isalpha()

if username_length > 12:
    print("Username should not be greater than 12 characters")
elif not username_space == -1:
    print("Your Username should not have space")
elif not username_isdigit:
    print("Username should not contain numeric values")
else:
    print(f"Hi {username}")