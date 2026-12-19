# Calculate the remainder of a number

num1 = float(input("Enter Dividend: "))
num2 = float(input("Enter Divisor: "))

rem = num1 % num2
if rem != 0:
    print("Remainder:", rem)
else:
    print("There is no remainder.")