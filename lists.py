# collection = single "variable" used to store multiple values.

# List = [] ordered and changeable. | Duplicates are fine.
# Set = {} unordered and immutable, but ADD/REMOVE OK. NO Duplicates
#Tuple = () Ordered and unchangeable. Duplicates OK. FASTER.


fruits = ("apple", "orange", "banana", "coconut" )

#(Like functions that can be used within collections)
#print(dir(fruits))
#print(help(fruits))
#print(len(fruits))
#print("apple" in fruits)


# ----------Lists------------
'''
fruits[0] = "pineapple"   
#replaces "apple" which is on index 0 with "pineapple".
'''

'''
fruits.append("dog")     
#Adds "dog"(or any data) at the last of the list.
'''

'''
#fruits.remove("apple")  
# Removes a value from the collection. Shows error when the value which has to be removed is not in collection.
'''

'''
fruits.insert(3, "pineapple")
# Inserts a particular value at a particular index
'''
#fruits.sort() 
#fruits.reverse()
#fruits.clear()

'''
print(fruits.index("coconut"))
# Gives the index number as an output of a particular value.
'''

'''
print(fruits.count("apple"))
# Counts the number of value in a collection.
'''

#print(fruits)




# print(fruits[0])

#for fruit in fruits:
#    print(fruit)'''


#------------SETS--------------
'''

#fruits.add("pineapple")
#fruits.remove("apple")
#fruits.pop()
#fruits.clear()
'''


#--------TUPLE----------


#print(fruits.index("coconut"))
#print(fruits.count("coconut"))
