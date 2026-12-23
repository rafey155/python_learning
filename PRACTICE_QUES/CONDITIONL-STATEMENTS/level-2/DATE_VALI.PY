# Date validation
# Take day, month and year as input.
# Check whether the entered date is valid, including February and leap years.

day = int(input("Enter day here: "))
month = int(input("Enter month here: "))
year = int(input("Enter year here: "))

if month < 1 or month > 12:
    print("Invalid month")

else:
    leap_year = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    if month == 2:
        if leap_year:
            max_days = 29
        else:
            max_days = 28

    elif month in [4, 6, 9, 11]:
        max_days = 30

    else:
        max_days = 31

    
    if day >= 1 and day <= max_days:
        print("Valid date")
    else:
        print("Invalid date")
        