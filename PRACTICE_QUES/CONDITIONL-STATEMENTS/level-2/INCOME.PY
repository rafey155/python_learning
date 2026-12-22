# Income tax calculator
# Annual income	Tax rate
# Up to ₹3 lakh	0%
# ₹3–6 lakh	5%
# ₹6–9 lakh	10%
# Above ₹9 lakh	15%
# Calculate tax using progressive slabs, not by applying the final slab rate to the entire income.

inc = float(input("Enter Your Income amount. "))
if inc <= 300000:
    tax = inc * 0
elif inc <= 600000:
    tax = (300000 * 0) + ((inc - 300000) * 0.05)
elif inc <= 900000:
    tax = (300000 * 0) + (300000 * 0.05) + ((inc - 600000) * 0.10)
else:
    tax = (300000 * 0) + (300000 * 0.05) + (300000 * 0.10) + ((inc - 900000) * 0.15)
print("Tax amount is :- ",tax)