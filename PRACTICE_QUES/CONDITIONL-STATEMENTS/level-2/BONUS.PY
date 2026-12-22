# Employee bonus calculator
# Calculate an employee's bonus:
# - Experience below 1 year: No bonus.
# - 1–3 years: 5% of salary.
# - 3–5 years: 10% of salary.
# - Above 5 years: 15% of salary.
sal = int(input("Enter your salary."))
year = float(input("Enter the year of Experience you have. "))
if year < 1:
    bonus = "You dont have the required Exp.."
elif year <= 3:
    bonus = (sal * 0.05)
elif year <= 5:
    bonus = (sal * 0.10)
else:
    bonus = (sal * 0.15)
print(bonus)