# Check whether an entered character is an alphabet, digit or special character.
val = input("Enter the character")
alpha = val.isalpha()
digit = val.isdigit()
if alpha:
    print("character is alphabet.")
elif digit:
    print("character is digit")
else:
    print("character is special character.")