# Thomas Hall
# 11/03/2026
# P2LAB2 - Vehicle MPG Dictionary (CTI-110-2901)
# This program stores the MPG of four vehicles in a dictionary, asks the user
# to pick a vehicle and a number of miles, and displays the gallons of gas
# needed for the trip.

# PSEUDOCODE
# 1. Create a dictionary with the vehicle names as keys and MPG as values
# 2. Store the dictionary's keys in a variable and print it
# 3. Ask the user to enter a vehicle (must match a key exactly)
# 4. Look up and display that vehicle's MPG
# 5. Ask the user how many miles they will drive (converted to float)
# 6. Calculate gallons needed = miles / mpg
# 7. Display the gallons needed, rounded to 2 decimal places, using an f-string

# Step 1: create the dictionary
vehicle_mpg = {
    "Camaro": 18.21,
    "Prius": 52.36,
    "Model S": 110,
    "Silverado": 26
}

# Step 2: store the keys in a variable and print it
keys = vehicle_mpg.keys()
print(keys)
print()

# Steps 3-4: get the vehicle and show its MPG
vehicle = input("Enter a vehicle to see it's mpg: ")
print()
mpg = vehicle_mpg[vehicle]
print(f"The {vehicle} gets {mpg} mpg.")
print()

# Step 5: get the miles
miles = float(input(f"How many miles will you drive the {vehicle}? "))
print()

# Step 6: calculate the gallons of gas needed
gallons = miles / mpg

# Step 7: display the result
print(f"{gallons:.2f} gallon(s) of gas are needed to drive the {vehicle} {miles} miles.")
