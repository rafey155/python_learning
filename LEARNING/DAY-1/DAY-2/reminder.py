# Calculate the remainder of a number

num1 = int(input("Enter Divident: "))
num2 = int(input("Enter Divisor : "))

rem = num1 % num2 
if rem != 0:
    print("The remender is ", rem)
else:
    print("There is no remender. ")