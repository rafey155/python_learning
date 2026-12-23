# ATM withdrawal
# Take account balance and withdrawal amount.
# Check:
# - Whether the withdrawal amount is positive.
# - Whether the amount is a multiple of 100.
# - Whether sufficient balance is available.
# - If all conditions pass, deduct the amount.

bal = int(input("Enter the Amount. "))
main_bal = 10000

pos = bal > 0
mul = bal % 100 == 0
suffi = bal <= main_bal

if pos and mul and suffi:
    print("Withdrawal successfull")
    print("The remening balance is : ", main_bal - bal)
else:
    print("Withdrawal denide")

    if not pos:
        print("Please enter valid amount")
    elif not mul:
        print("Please enter amount in multiple of 100")
    elif not suffi:
        print("You dont have sufficient balance.")
