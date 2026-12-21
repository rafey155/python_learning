# Check whether a year is a century year.
year = int(input("Enter year."))
if year % 100 == 0 and year >= 100:
    print("This is century")
elif year <= 99:
    print("Enter a vlid year.")
else:
    print("This is not a century")