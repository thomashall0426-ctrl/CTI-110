# Thomas Hall
# 11/23/2026
# P5LAB - Self-Checkout Change (CTI-110-2901)
# This program simulates a self-checkout machine. A random total is generated,
# the user enters the cash they put in, and the program displays the change
# owed as dollars, quarters, dimes, nickels, and pennies.

# PSEUDOCODE
# disperse_change(change):
#    1. Convert the change to whole cents
#    2. Work out how many dollars, quarters, dimes, nickels, and pennies
#       are needed using // and subtraction
#    3. Display each coin that is needed (singular for 1, plural for more)
#    4. If nothing is owed, display "No change"
#
# main():
#    1. Generate a random total owed and display it
#    2. Ask the user how much cash they will put in
#    3. Calculate the change owed (cash - total)
#    4. Display the change, then call disperse_change() with it

import random


def disperse_change(change):
    # convert to whole cents (round() avoids float errors)
    cents = int(round(change * 100))

    dollars = cents // 100
    cents = cents - dollars * 100

    quarters = cents // 25
    cents = cents - quarters * 25

    dimes = cents // 10
    cents = cents - dimes * 10

    nickels = cents // 5
    cents = cents - nickels * 5

    pennies = cents

    # display only the coins that are needed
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


def main():
    # random amount owed for the purchase
    total = round(random.uniform(0.01, 100.00), 2)
    print(f"You owe ${total:.2f}")

    cash = float(input("How much cash will you put in the self-checkout? "))

    change = round(cash - total, 2)

    if change < 0:
        print("That is not enough cash to cover the purchase.")
    else:
        print(f"Change is: ${change:.2f}")
        print()
        disperse_change(change)


main()
