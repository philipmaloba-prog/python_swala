# list-is a collection used to store items in variables
# lists are mutable
items=['porsche','bugatti','mazda','mercedez','audi']
print(items)
# acccessing items in a list
print(items[1])
print(items[2])
print(items[3])

# slicing
# we want to print from index 0 to 3,
print(items[0:4])
print(items[1:5])
print(items[2:4])

# print from index 3 and above
print(items[3:])
# index 2 and below
print(items[:3])
print(items[:5])

# lists are mutable they can be updated
# add BMW at the end of the list
items.append("BMW")
print(items)
# adding in a specific position
items.insert(2,"Toyota")
print(items)
# delete an item
items.pop()  
print(items)
items.pop(2)
print(items)

items.remove("mazda")
print(items)

# clear everything
items.clear()
print(items)