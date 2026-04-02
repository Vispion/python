#Interrogator Program.

name = input("Enter the Name of the Subject: ")
age = int(input("Enter the Age of the Subject: "))
gender = input("Enter the sex of the Subject[Male/Female]: ")
behaviour_rationality = bool(input("Was the Behaviour of the Subject rational?[True/False]: "))
abnormilities = bool(input("Was anything abnormal with the Subject?[True/False]: "))
biological_markers = input("Enter a specific Bio marker of the Subject: ")

print(f"The name of the Subject is {name} and is {age} years old. Sex is {gender}.")

if behaviour_rationality == True:
    print("Nothing to worry about")
else:
    print(f"Immidiately report the behaviours to the Seniors!")

print(f"The {biological_markers} should be reported to the Doctors.")


