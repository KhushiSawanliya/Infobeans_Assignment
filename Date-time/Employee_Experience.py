'''Employee Joining & Experience System

Create an employee experience calculator.

Read:

Employee name
Joining date
Current date

Calculate:

Total days worked
Total years worked
Total months approximately
Experience in Years Months Days
Whether employee has completed 1 year
Whether employee has completed 5 years'''

import datetime from datetime ,timedelta

name = input("Enter Name: ")
j_day = strptime(input("Enter Joining Date: "))
years = input("Years of Experience: ")
month = input("Months of Experience: ")
days = input("Days of Experience: ")

y = j_day.year - years
m = j_day.month - month
d = j_day.day - days

w_day = datetime.strptime(d,"-",m,"-",y,"%d-%m-%y")

days = j_day - W_day
print(days)