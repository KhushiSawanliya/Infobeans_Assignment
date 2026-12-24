'''Create a program that accepts the user's date of birth and calculates:

Current age in years
Completed months
Total number of days lived
Next birthday date
Number of days remaining for the next birthday'''

from datetime import datetime,timedelta,date
# today = datetime.now()
# dob = input("Enter DOB: ")
# bday = datetime.strptime(dob,"%d-%m-%Y")

# age = today.year - bday.year
# t_day = today - bday
# if today.month - bday.month < 0:
#     next_bday = bday.replace(year = today.year)
# else :
#     next_bday = bday.replace(year = today.year + 1)
# days = next_bday - today

# print("Age:",age,"years")
# print("Total Days Lived:",t_day,"days")
# print("Next Birthday:",next_bday)
# print("Days Remaining:",days)

now = date.today()

day = date(2027,4,10)
days = day - now
print(days)