# Check whether a character is uppercase or lowercase.
stri = input("Enter the Character.")
upper = stri.isupper()
lower = stri.islower()
if upper == True:
    print("This is upper case")
elif lower == True:
    print("This is lower case")
else:
    print("Enter a valid character")