# Thomas Hall
# 11/23/2026
# P4LAB1 - Turtle House (CTI-110-2901)
# This program uses turtle graphics to draw a house: a square with a
# triangle roof on top. The square is drawn with a for loop and the
# triangle is drawn with a while loop.

# PSEUDOCODE
# 1. Create the screen and change the background color
# 2. Create the turtle and change its color and pen size
# 3. Draw the square (the walls) using a for loop that repeats 4 times:
#       move forward 150, turn left 90 degrees
# 4. Move the turtle up to the top-left corner of the square
# 5. Draw the triangle (the roof) using a while loop that repeats 3 times:
#       move forward 150, turn left 120 degrees
# 6. Hide the turtle and keep the window open until it is clicked

import turtle

# Steps 1-2: set up the screen and the turtle
screen = turtle.Screen()
screen.bgcolor("lightblue")

house = turtle.Turtle()
house.color("darkred")
house.pensize(3)
house.speed(3)

# Step 3: draw the square with a for loop
for side in range(4):
    house.forward(150)
    house.left(90)

# Step 4: move to the top-left corner without drawing
house.penup()
house.left(90)
house.forward(150)
house.right(90)
house.pendown()

# Step 5: draw the triangle roof with a while loop
sides_drawn = 0
while sides_drawn < 3:
    house.forward(150)
    house.left(120)
    sides_drawn = sides_drawn + 1

# Step 6: finish up
house.hideturtle()
screen.exitonclick()
