# Thomas Hall
# 11/03/2026
# P2HW1 - Travel Expenses Formatted (CTI-110-2901)
# This program asks the user for a travel budget, a destination, and the
# estimated cost of gas, accommodation, and food. It adds up the expenses,
# subtracts them from the budget, and displays the remaining balance in
# neat columns with dollar signs and two decimal places.

# PSEUDOCODE
# 1. Display a message explaining what the program does
# 2. Ask the user to enter their budget and store it
# 3. Ask the user to enter their travel destination and store it
# 4. Ask the user how much they will spend on gas and store it
# 5. Ask the user how much they will spend on accommodation and store it
# 6. Ask the user how much they will spend on food and store it
# 7. Add gas + accommodation + food to get the total expenses
# 8. Subtract the total expenses from the budget to get the remaining balance
# 9. Display the destination, budget, each expense, and the remaining balance
#    with a $ before each amount and 2 decimal places, giving every label
#    the same width so the values line up in a column

# Step 1: explain the program
print("This program calculates and displays travel expenses")
print()

# Steps 2-6: get the user's input (float() converts the typed text to a
# decimal number so amounts like 45.50 work)
budget = float(input("Enter Budget: "))
print()
destination = input("Enter your travel destination: ")
print()
gas = float(input("How much do you think you will spend on gas? "))
print()
hotel = float(input("Approximately, how much will you need for accomodation/hotel? "))
print()
food = float(input("Last, how much do you need for food? "))
print()

# Step 7: add up all of the expenses
total_expenses = gas + hotel + food

# Step 8: subtract the expenses from the budget
remaining = budget - total_expenses

# Step 9: display the results in aligned columns
# (:<18 left-aligns each label in a width of 18 characters,
#  :.2f shows the amount with 2 places after the decimal)
print("------------Travel Expenses------------")
print(f"{'Location:':<18}{destination}")
print(f"{'Initial Budget:':<18}${budget:.2f}")
print(f"{'Fuel:':<18}${gas:.2f}")
print(f"{'Accomodation:':<18}${hotel:.2f}")
print(f"{'Food:':<18}${food:.2f}")
print("-" * 40)
print()
print(f"{'Remaining Balance:':<20}${remaining:.2f}")
