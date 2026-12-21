# Check whether a number is a two-digit number.

num = int(input("Enter the number : "))
if abs(num) >= 10 and abs(num) <= 99:
    print("The number is TWO digit number.")
else:
    print("Number is not two digit number.")