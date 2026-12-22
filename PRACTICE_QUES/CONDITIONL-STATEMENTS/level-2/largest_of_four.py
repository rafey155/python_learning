# Largest of four numbers
a = int(input("Enter first number. "))
b = int(input("Enter second number. "))
c = int(input("Enter third number. "))
d = int(input("Enter fourth number. "))
if a > b and a > c and a > d:
    print("A is gretest", a)
elif b > a and b > c and b > d :
    print("B is gretest", b)
elif c > a and c > b and c > d:
    print("C is gretest", c)
else:
    print("D is gretest", d)