# Thomas Hall
# 11/03/2026
# P2HW2 - Module Grades (CTI-110-2901)
# This program asks for six module grades, stores them in a list, and
# displays the lowest grade, highest grade, sum, and average.

# PSEUDOCODE
# 1. Ask the user for the grade for Module 1 through Module 6
#    (one input statement for each, converted to float)
# 2. Store all six grades in a list called module_grades
# 3. Find the lowest grade in the list with min()
# 4. Find the highest grade in the list with max()
# 5. Add up all the grades in the list with sum()
# 6. Divide the sum by the number of grades with len() to get the average
# 7. Display the results lined up in a column, with the average
#    shown to 2 decimal places

# Steps 1-2: get each grade and store them in a list
grade1 = float(input("Enter grade for Module 1: "))
grade2 = float(input("Enter grade for Module 2: "))
grade3 = float(input("Enter grade for Module 3: "))
grade4 = float(input("Enter grade for Module 4: "))
grade5 = float(input("Enter grade for Module 5: "))
grade6 = float(input("Enter grade for Module 6: "))

module_grades = [grade1, grade2, grade3, grade4, grade5, grade6]

# Steps 3-6: calculate the results from the list
lowest = min(module_grades)
highest = max(module_grades)
total = sum(module_grades)
average = total / len(module_grades)

# Step 7: display the results
print()
print("------------Results------------")
print(f"{'Lowest Grade:':<20}{lowest}")
print(f"{'Highest Grade:':<20}{highest}")
print(f"{'Sum of Grades:':<20}{total}")
print(f"{'Average:':<20}{average:.2f}")
print("-" * 40)
