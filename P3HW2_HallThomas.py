# Thomas Hall
# 11/23/2026
# P3HW2 - Employee Pay (CTI-110-2901)
# This program asks for an employee's name, hours worked, and pay rate. It
# calculates overtime pay (1.5 times the rate after 40 hours), regular pay,
# and gross pay, then displays the results.

# PSEUDOCODE
# 1. Ask the user for the employee's name, hours worked, and pay rate
#    (hours and pay rate are converted to float)
# 2. If the hours worked are more than 40:
#       overtime hours = hours - 40
#       overtime pay = overtime hours * (pay rate * 1.5)
#       regular pay = 40 * pay rate
#    Else:
#       overtime hours = 0
#       overtime pay = 0
#       regular pay = hours * pay rate
# 3. Gross pay = regular pay + overtime pay
# 4. Display the employee name, hours worked, pay rate, overtime hours,
#    overtime pay, regular pay, and gross pay in aligned columns

# Step 1: get the input
name = input("Enter employee's name: ")
hours = float(input("Enter number of hours worked: "))
rate = float(input("Enter employee's pay rate: "))

# Steps 2-3: calculate the pay using if/else
if hours > 40:
    overtime_hours = hours - 40
    overtime_pay = overtime_hours * (rate * 1.5)
    regular_pay = 40 * rate
else:
    overtime_hours = 0.0
    overtime_pay = 0.0
    regular_pay = hours * rate

gross_pay = regular_pay + overtime_pay

# Step 4: display the results
regular_text = f"${regular_pay:.2f}"
gross_text = f"${gross_pay:.2f}"

print("-" * 37)
print("Employee name:  ", name)
print()
print(f"{'Hours Worked':<15}{'Pay Rate':<12}{'OverTime':<12}{'OverTime Pay':<20}{'RegHour Pay':<20}{'Gross Pay'}")
print("-" * 98)
print(f"{hours:<15}{rate:<12}{overtime_hours:<12}{overtime_pay:<20.2f}{regular_text:<21}{gross_text}")
