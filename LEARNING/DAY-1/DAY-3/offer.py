# Question: Calculate the final price after applying a discount.
# Purchase amount	Discount
# Below ₹1,000	0%
# ₹1,000–₹4,999	10%
# ₹5,000–₹9,999	20%
# ₹10,000 or above	30%

amt = int(input("Enter the amount. "))
if amt <= 1000:
    bill = amt
elif amt > 1000 and amt <= 4999:
    bill = amt - (amt * 0.1)
elif amt >= 5000 and amt <= 9999:
    bill = amt - (amt * 0.2)
else:
   bill = amt - (amt * 0.3)
print("the bill is, ", bill)