''' Logical operators = Helps to evaluate multiple conditions (or, and, not)'''
#or = At least one condition must be true [Makes the entire statement TRUE]
#and = BOTH the conditions must be true.
#not = Inverts the condition (not false, not true)

'''temp = 20
is_raining = True

if temp > 35 or temp < 3 or is_raining:
    print("The outdoor event is cancelled :(")
else:
    print ("The outdoor event is still scheduled :)")'''


temp =15
is_sunny = False

if temp >=25 and is_sunny:
    print("TOoo Hot... Just like you ;)")
    print ("Its Sunny")
elif temp <= 0 and is_sunny:
     print("TOoo cold... Just like my ice cream ;)")
     print ("Its Sunny")
elif 28 > temp > 0 and is_sunny:
    print ("Its warm outside")
    print ("Its Sunny")
if temp >=25 and not is_sunny:
    print("TOoo Hot... Just like you ;)")
    print ("Its Cloudy")
elif temp <= 0 and not is_sunny:
     print("TOoo cold... Just like my ice cream ;)")
     print ("Its Cloudy")
elif 28 > temp < 0 and not is_sunny:
    print ("Its warm outside")
    print ("Its Cloudy")
else:
    print('Go have some sleep')