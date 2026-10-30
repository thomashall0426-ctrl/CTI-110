# Thomas Hall
# 10/30/2026
# P1HW2(CTI-110-2901)
# This program asks the user for a travel budget, a destination, and the
# estimated cost of gas, accommodation, and food. It adds up the expenses,
# subtracts them from the budget, and displays the remaining balance.

# PSEUDOCODE
# 1. This Program will be used by the user to make a travel budget
# 2. Ask the user to enter their budget and store it
# 3. Ask the user to enter their travel destination and store it
# 4. Ask the user how much they will spend on gas and store it
# 5. Ask the user how much they will spend on accommodation and store it
# 6. Ask the user how much they will spend on food and store it
# 7. Add gas + accommodation + food to get the total expenses
# 8. Subtract the total expenses from the budget to get the remaining balance
# 9. Display the destination, budget, each expense, and the remaining balance

# Step 1: explain the program
print("This program calculates and displays travel expenses")
print()

# Steps 2-6: get the user's input (int() converts the typed text to a number)
budget = int(input("Enter Budget: "))
print()
destination = input("Enter your travel destination: ")
print()
gas = int(input("How much do you think you will spend on gas? "))
print()
hotel = int(input("Approximately, how much will you need for accomodation/hotel? "))
print()
food = int(input("Last, how much do you need for food? "))
print()

# Step 7: add up all of the expenses
total_expenses = gas + hotel + food

# Step 8: subtract the expenses from the budget
remaining = budget - total_expenses

# Step 9: display the results
print("------------Travel Expenses------------")
print("Location:", destination)
print("Initial Budget:", budget)
print()
print("Fuel:", gas)
print("Accomodation:", hotel)
print("Food:", food)
print()
print("Remaining Balance:", remaining)
