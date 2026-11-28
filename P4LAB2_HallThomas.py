# Thomas Hall
# 11/23/2026
# P4LAB2 - Multiplication Table (CTI-110-2901)
# This program asks for an integer and displays its multiplication table from
# 1 to 12 (negative numbers are not accepted), then asks if the user wants to
# run the program again.

# PSEUDOCODE
# 1. Set run_again to "yes" so the program runs at least once
# 2. While run_again is "yes" (while loop):
#       a. Ask the user to enter an integer
#       b. If the integer is 0 or greater:
#             for each number from 1 to 12 (for loop),
#             display integer * number = result
#          Else (the integer is negative):
#             display a message that negative numbers are not accepted
#       c. Ask the user if they want to run the program again
#          ("yes" runs again, "no" ends the loop)
# 3. When the loop ends, display "Exiting program..."

# Step 1: start with "yes" so the loop runs the first time
run_again = "yes"

# Step 2: while loop repeats the whole program
while run_again == "yes":
    number = int(input("Enter an integer: "))
    print()

    # decision: positive (or zero) vs. negative
    if number >= 0:
        # for loop displays the table from 1 to 12
        for multiplier in range(1, 13):
            print(f"{number} * {multiplier} = {number * multiplier}")
    else:
        print("This program does not handle negative numbers.")

    print()
    run_again = input("Would you like to run the program again? ")
    print()

# Step 3: exit message
print("Exiting program...")
