# Electricity bill

# Calculate the bill using these slabs:

unit =int(input("Enter the Unit consumed. "))
if unit <= 100:
    bill = unit*3
elif unit <= 200:
    bill = (100 * 3) + ((unit - 100) * 5)
elif unit > 200:
    bill = (100 * 3) + (100 * 5) + ((unit - 200) * 8)
print(bill)