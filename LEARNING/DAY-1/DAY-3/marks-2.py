# Write a Python program that accepts marks and displays the grade.
# Marks	Grade
# 90–100	A+
# 80–89	A
# 70–79	B
# 60–69	C
# 40–59	D
# Below 40	Fail
marks = float(input("Enter your marks :"))
if marks < 0 or marks > 100:
    result = "Please Enter a valid marks. "
elif marks >= 90:
    result = "Pass with garde A+"
elif marks >= 80:
    result = "Pass with garde A"
elif marks >= 70:
    result = "Pass with garde B"
elif marks >= 60:
    result = "Pass with garde C"
elif marks >= 40:
    result = "Pass with garde D"
else:
    result = "sorry you are fail"
print(result)