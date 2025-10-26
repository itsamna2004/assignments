##assignmets
## write a program to calculate how many days and seconds old a person is:
from datetime import datetime, date, time, timedelta, timezone

birthdate = input("Inform your birthdate (YYYY-MM-DD): ")
date_format = datetime.strptime(birthdate, "%Y-%m-%d")
now = datetime.now()
age = now - date_format
days_old = age.days
seconds_old = age.total_seconds()
print(f"You are {days_old} days old.")
print(f"That’s approximately {int(seconds_old)} seconds old.")
##Done

##ask for an upcoming event date(eg. exam or trip) and display how many days, hours, and minutes are left:

trip_start = input("Enter the date and time of your event (YYYY-MM-DD HH:MM): ")
trip_date = datetime.strptime(trip_start, "%Y-%m-%d %H:%M")
now = datetime.now()
time_left = trip_date - now
days = time_left.days
hours, remainder = divmod(time_left.seconds, 3600)
minutes, _ = divmod(remainder, 60)
if time_left.total_seconds() > 0:
    print(f"Time left until your event: {days} days, {hours} hours, and {minutes} minutes.")
else:
    print("The event date has already passed!")
##Done

##take a date input (e.g.2025-10-20) and display it in this format:20th october, 2025

data = input("Enter a date (YYYY-MM-DD): ")
date_obj = datetime.strptime(data, "%Y-%m-%d")
def get_day_suffix(day):
    if 11 <= day <= 13:
        return "th"
    elif day % 10 == 1:
        return "st"
    elif day % 10 == 2:
        return "nd"
    elif day % 10 == 3:
        return "rd"
    else:
        return "th"

day = date_obj.day
month = date_obj.strftime("%B")  
year = date_obj.year
suffix = get_day_suffix(day)
print(f"{day}{suffix} {month}, {year}")
##Done

##modify your age calculator to show an error if the user enters a future date.

birthdate = input("Enter your date of birth (YYYY-MM-DD): ")
str = datetime.strptime(birthdate, "%Y-%m-%d")
now = datetime.now()
if str> now:
    print("Error: The date of birth cannot be in the future!")
else:
    age = now -str
    days_old = age.days
    seconds_old = age.total_seconds()
    print(f"You are {days_old} days old.")
    print(f"That’s approximately {int(seconds_old)} seconds old.")
##Done

##ask the user to enter two times (HH:MM:SS) and print the difference between them in hours and minutes:

College_time = input("Enter the first time (HH:MM:SS): ")
Off_time = input("Enter the second time (HH:MM:SS): ")

time_format = "%H:%M:%S"
College_time = datetime.strptime(time1_input, time_format)
Off_time= datetime.strptime(time2_input, time_format)

time_diff = abs(College_time - Off_time)

hours = time_diff.seconds // 3600
minutes = (time_diff.seconds % 3600) // 60

print(f"Difference: {hours} hour(s) and {minutes} minute(s).")
###Done

##let the user enter multiple names and birthdates, then display whose birthday is coming next"

people = []
n = int(input("How many people do you want to find the closest one birthdate? "))

for i in range(n):
    name = input(f"Enter name #{i+1}: ")
    data_input = input(f"Enter {name}'s birthdate (YYYY-MM-DD): ")
    data = datetime.strptime(data_input, "%Y-%m-%d")
    people.append((name, data))

today = datetime.now().date()

def next_birthday(bday):
    this_year_bday = bday.replace(year=today.year)
    if this_year_bday < today: 
        this_year_bday = bday.replace(year=today.year + 1)
    return this_year_bday

closest_person = None
shortest_gap = timedelta(days=9999)

for name, data in people:
    nb = next_birthday(data.date())
    days_until = (nb - today).days
    if days_until < shortest_gap.days:
        shortest_gap = timedelta(days=days_until)
        closest_person = (name, nb)

if closest_person:
    name, next_bday = closest_person
    print(f"\n🎉 {name}'s birthday is coming next on {next_bday.strftime('%d %B, %Y')}!")
    print(f"That's in {shortest_gap.days} day(s)!")
else:
    print("No birthdays found.")
# ##Done
