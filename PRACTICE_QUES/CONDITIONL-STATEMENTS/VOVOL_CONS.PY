# Check whether a character is a vowel or consonant, considering uppercase and lowercase.
val = input("Enter the character : ")
upper = val.isupper()
lower = val.islower()
num = val.isnumeric()
if val in "aeiou" or val in "AEIOU":
    print("Character is vovel")
elif num:
    print("Enter a valid character.") 
else:
    print("character is consonents.")