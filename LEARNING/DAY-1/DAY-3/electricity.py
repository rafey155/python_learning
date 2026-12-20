# Calculate the electricity bill based on units consumed:
# Units	Rate
# First 100 units	₹5/unit
# Next 100 units	₹7/unit
# Above 200 units	₹10/unit

unit = int(input("Enter the Unit consumed : "))
if unit <= 100:
    bill = unit * 5
elif unit <= 200:
    bill = (100 * 5 ) + ((unit - 100)* 7)
else:
    bill = (100 * 5) + (100 * 7) + ((unit - 200) * 10)
print("The bill is ",bill)