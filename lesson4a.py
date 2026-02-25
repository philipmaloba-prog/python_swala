# Nested if==it is when you put an if inside an if
age = int(input("enter your age:"))
weight = float(input("enter your weight:"))

if age >=17:
    if weight>=50:
        print("You can donate blood")
    else:
        print("You are underweight")    
else:
    print("You are underage")        