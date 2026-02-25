income=float(input("enter your salary"))
if income<0:
    print("invalid salary")
elif income >0 and income<=5999:
    print("Monthly contribution 150.00")
elif  income>6000 and  income<=7999:
    print("Monthly contribution 300.00")
elif  income>8000 and income <=11999:
    print("Monthly contribution 400.00")
elif income>12000 and income<=14999:
    print("Monthly contribution 500.00")    
elif income>15000 and income<=19999:
    print("Monthly contribution 600.00")
elif income>20000 and income<=24999:
    print("Monthly contribution 750.00")    
elif income>25000 and income<=29999:
    print("Monthly contribution 850.00")
elif income>30000 and income<=49999:
    print("Monthly contribution 1000.00")    
elif income>50000 and income<=99999:
    print("Monthly contribution 1500.00")
else: 
    print("Monthly contribution 2000.00") 