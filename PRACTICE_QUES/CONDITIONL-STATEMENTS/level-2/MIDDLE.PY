# Middle number
# Take three distinct numbers and find the middle value.

a1 = int(input("Enter the Number 1 "))
a2 = int(input("Enter the Number 2 "))
a3 = int(input("Enter the Number 3 "))

if a1 > a2 and a1 < a3:
    print("Middle number is ", a1)
elif a2 > a1 and a2 < a3:
    print("Middle number is ",a2)
else:
    print ("Middle number is ", a3)

