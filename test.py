start_year=int(input("Enter start_year"))
end_year=int(input("Enter end_year"))
print("leap years between",start_year,"and",end_year)

for year in range(start_year,end_year+1):
 if(year% 4==0 and year% 100!=0) or (year% 400==0):
  print(year)