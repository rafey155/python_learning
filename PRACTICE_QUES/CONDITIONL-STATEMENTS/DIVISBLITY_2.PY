# Check whether a number is divisible by either 3 or 5.
num = int(input("Ente the number :"))
if num % 3 == 0 and num % 5 == 0 :
    print("Number is divisble by 3 and 5 both")
elif num % 5 == 0 :
    print("Number is divisble by 5 only.")
elif num % 3 == 0 :
    print("Number is divisble by 3 only.")
else:
    print("Number is not divisible by either 3 or 5.")