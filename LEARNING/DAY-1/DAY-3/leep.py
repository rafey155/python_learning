# Leap Year Checker

# Take a year as input and check whether it is a leap year.

# Hint:
# - Divisible by 400 → Leap year.
# - Divisible by 100 → Not a leap year.
# - Divisible by 4 → Leap year.
# - Otherwise → Not a leap year.

year = int(input("Enter the year"))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("This is a  leep year")
else:
    print("This is not a leep year")