# Dictionary-it uses key value pair approach
person={
    'first_name':'philip',
    'last_name':'maloba',
    'age':20,
    'favorite_colors':['blue','black','white'],
    'salary':50000
}
print(person)
print(person['first_name'])
# add a new key value pair
person['passport']="mwecheche"
print(person)

# update a key value pair
person['age']=34
print(person)
# if want to delete
del person['passport']
print(person)