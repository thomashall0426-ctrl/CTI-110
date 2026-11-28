# Thomas Hall
# 11/23/2026
# P4HW2 - Payroll for Multiple Employees (CTI-110-2901)
# This program calculates gross pay for multiple employees (overtime is 1.5
# times the pay rate after 40 hours). It stops when the user enters "Done"
# and then displays the total overtime pay, regular pay, gross pay, and the
# number of employees entered.

# PSEUDOCODE
# 1. Set the totals (overtime pay, regular pay, gross pay, employees) to 0
# 2. Ask for the employee's name or "Done"
# 3. While the name is not exactly "Done" (sentinel loop):
#       a. Ask for the hours worked and the pay rate
#       b. If hours are more than 40:
#             overtime hours = hours - 40
#             overtime pay = overtime hours * (pay rate * 1.5)
#             regular pay = 40 * pay rate
#          Else:
#             overtime hours = 0, overtime pay = 0
#             regular pay = hours * pay rate
#       c. Gross pay = regular pay + overtime pay
#       d. Display the employee's results
#       e. Add this employee's pay to the running totals and add 1 to
#          the number of employees
#       f. Ask for the next employee's name or "Done"
# 4. When "Done" is entered, display the totals

# Step 1: running totals
total_overtime = 0.0
total_regular = 0.0
total_gross = 0.0
employee_count = 0

# Step 2: get the first name (or "Done")
name = input('Enter employee\'s name or "Done" to terminate: ')

# Step 3: sentinel loop - keeps going until the name is exactly "Done"
while name != "Done":
    hours = float(input(f"How many hours did {name} work? "))
    rate = float(input(f"What is {name}'s pay rate? "))

    # calculate pay with if/else
    if hours > 40:
        overtime_hours = hours - 40
        overtime_pay = overtime_hours * (rate * 1.5)
        regular_pay = 40 * rate
    else:
        overtime_hours = 0.0
        overtime_pay = 0.0
        regular_pay = hours * rate

    gross_pay = regular_pay + overtime_pay

    # display this employee's results
    regular_text = f"${regular_pay:.2f}"
    gross_text = f"${gross_pay:.2f}"

    print()
    print("Employee name:  ", name)
    print()
    print(f"{'Hours Worked':<15}{'Pay Rate':<12}{'OverTime':<12}{'OverTime Pay':<20}{'RegHour Pay':<20}{'Gross Pay'}")
    print("-" * 88)
    print(f"{hours:<15}{rate:<12.2f}{overtime_hours:<12}{overtime_pay:<20.2f}{regular_text:<21}{gross_text}")
    print()
    print()

    # add to the running totals
    total_overtime = total_overtime + overtime_pay
    total_regular = total_regular + regular_pay
    total_gross = total_gross + gross_pay
    employee_count = employee_count + 1

    # ask for the next employee
    name = input('Enter employee\'s name or "Done" to terminate: ')

# Step 4: display the totals
print()
print("Total number of employees entered:", employee_count)
print(f"Total amount paid for overtime: ${total_overtime:.2f}")
print(f"Total amount paid for regular hours: ${total_regular:.2f}")
print(f"Total amount paid in gross: ${total_gross:.2f}")
