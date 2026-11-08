# Thomas Hall
# 11/03/2026
# P2LAB1 - Circle Calculator (CTI-110-2901)
# This program asks for the radius of a circle and calculates and displays
# the diameter, circumference, and area.

# PSEUDOCODE
# 1. Ask the user for the radius of the circle (converted to float)
# 2. Calculate the diameter:      diameter = 2 * radius
# 3. Calculate the circumference: circumference = 2 * pi * radius
# 4. Calculate the area:          area = pi * radius squared
# 5. Display the diameter with 1 decimal place, the circumference with
#    2 decimal places, and the area with 3 decimal places

import math

# Step 1: get the radius
radius = float(input("What is the radius of the circle? "))
print()

# Steps 2-4: calculate
diameter = 2 * radius
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2

# Step 5: display the results
print(f"The diameter of the circle is {diameter:.1f}")
print()
print(f"The circumference of the circle is {circumference:.2f}")
print()
print(f"The area of the circle is {area:.3f}")
