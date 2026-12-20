# traingle validation
a1 = float(input("Enter first angle of triangle : "))
a2 = float(input("Enter second angle of triangle : "))
a3 = float(input("Enter thord angle of triangle : "))

total  = (a1 + a2 + a3) == 180 
valid = a1 > 0 and a2 > 0 and a3 > 0
acute = a1 < 90 and a2 < 90 and a3 < 90
obtuce = a1 > 90 or a2 > 90 or a3 >90 
right =  a1 == 90 or a2 == 90 or a3 == 90

if total and valid and acute :
    print("The Triangle is valid and it is Acute angle triangle. ")
elif total and valid and obtuce :
    print("The triangle is valid and it is Obtuce angle triangle. ")
elif total and valid and right :
    print("The triangle is valide and it is Right angle triangle. ")
else:
    print("Enter a valid angle.")

