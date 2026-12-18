
sal = int(input("Enter your monthly salary: "))

annual_sal = sal * 12
monthly_saving = sal * 0.10
annual_saving = monthly_saving * 12
after_saving = sal - monthly_saving

print("Annual Salary:", annual_sal)
print("Monthly Savings:", monthly_saving)
print("Annual Savings:", annual_saving)
print("Salary After Savings:", after_saving)
print(type(annual_saving))
