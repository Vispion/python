'''
fruit =      ["apple", "orange", "banana", "coconut"]
vegetables = ["celery", "carrots", "potatoes"]
meats =      ["chicken", "fish", "turkey"]

groceries = [fruit, vegetables, meats]'''

groceries = [["apple", "orange", "banana", "coconut"], 
            ["celery", "carrots", "potatoes"], 
            ["chicken", "fish", "turkey"]]

#             [row] [column]
#print (groceries[1] [0])

for collection in groceries:
    for food in collection:
        print (food, end= " ")
    print()