# Thomas Hall
# 11/23/2026
# P3LAB - Making Change (CTI-110-2901)
# This program asks for an amount of money and displays the most efficient
# number of dollars, quarters, dimes, nickels, and pennies to make that amount.

# PSEUDOCODE
# 1. Ask the user for an amount of money as a float
# 2. Convert the amount to a whole number of cents (multiply by 100)
# 3. For each of dollars, quarters, dimes, nickels, and pennies:
#       count = cents // value of the coin
#       subtract (count * value) from the remaining cents
# 4. Display each coin that is needed (skip any that are 0):
#       one coin -> singular name, more than one -> plural name
# 5. If no coins were needed at all, display "No change"

amount = float(input("Enter the amount of money as a float: $"))

# Step 2: convert to whole cents (round() avoids float errors like 28.999)
cents = int(round(amount * 100))

# Step 3: work out how many of each coin
dollars = cents // 100
cents = cents - dollars * 100

quarters = cents // 25
cents = cents - quarters * 25

dimes = cents // 10
cents = cents - dimes * 10

nickels = cents // 5
cents = cents - nickels * 5

pennies = cents

# Steps 4-5: display only the coins that are needed
if dollars == 0 and quarters == 0 and dimes == 0 and nickels == 0 and pennies == 0:
    print("No change")
else:
    if dollars == 1:
        print("1 Dollar")
    elif dollars > 1:
        print(dollars, "Dollars")

    if quarters == 1:
        print("1 Quarter")
    elif quarters > 1:
        print(quarters, "Quarters")

    if dimes == 1:
        print("1 Dime")
    elif dimes > 1:
        print(dimes, "Dimes")

    if nickels == 1:
        print("1 Nickel")
    elif nickels > 1:
        print(nickels, "Nickels")

    if pennies == 1:
        print("1 Penny")
    elif pennies > 1:
        print(pennies, "Pennies")
