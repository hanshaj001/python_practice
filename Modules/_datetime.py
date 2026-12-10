from datetime import datetime, timedelta
# this is for shorthand
now = datetime.now()

# IF WE dont do like this then we need to do like this 
# print('Date',datetime.now().time())
# print("Current date and time:", now)
# print("Current date:", now.date())
# print("Current time:", now.time())
# print("Year:", now.year)
# print("Month:", now.month)
# print("Day:", now.day)
# print("Formatted date:", now.strftime("%d %B %Y"))

next_week = now + timedelta(days=2)
print("After 7 days:", next_week)

date_text = "25-12-2026"
parsed_date = datetime.strptime(date_text, "%d-%m-%Y")
print("Parsed date:", parsed_date)

print("Parsed date:", datetime.now().year)

datestring = '12/10/26'
print(datetime.strptime(datestring,'%d/%m/%y'))


