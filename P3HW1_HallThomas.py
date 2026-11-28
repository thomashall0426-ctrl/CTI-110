# Thomas Hall
# 11/23/2026
# P3HW1 - Debugging Grades (CTI-110-2901)
# This program takes six module grades, determines the lowest, highest, sum,
# and average, and displays the letter grade for the average.

# PSEUDOCODE
# 1. Ask the user for the grade for Module 1 through Module 6 (as floats)
# 2. Store the six grades in a list called grades
# 3. Find the lowest, highest, sum, and average of the grades
# 4. Display the results
# 5. Determine the letter grade for the average:
#       90+ = A, 80+ = B, 70+ = C, 60+ = D, otherwise F
# 6. Display the letter grade

# Enter grades for six modules
mod_1 = float(input('Enter grade for Module 1: '))
mod_2 = float(input('Enter grade for Module 2: '))
mod_3 = float(input('Enter grade for Module 3: '))
mod_4 = float(input('Enter grade for Module 4: '))
mod_5 = float(input('Enter grade for Module 5: '))
mod_6 = float(input('Enter grade for Module 6: '))

# add grades entered to a list
grades = [mod_1, mod_2, mod_3, mod_4, mod_5, mod_6]

# determine lowest, highest, sum and average for grades
low = min(grades)
high = max(grades)
total = sum(grades)
avg = total / len(grades)

# display the results
print()
print('------------Results------------')
print(f"{'Lowest Grade:':<20}{low}")
print(f"{'Highest Grade:':<20}{high}")
print(f"{'Sum of Grades:':<20}{total}")
print(f"{'Average:':<20}{avg:.2f}")
print('-' * 40)

# determine letter grade for average
if avg >= 90:
    print('Your grade is: A')
elif avg >= 80:
    print('Your grade is: B')
elif avg >= 70:
    print('Your grade is: C')
elif avg >= 60:
    print('Your grade is: D')
else:
    print('Your grade is: F')
