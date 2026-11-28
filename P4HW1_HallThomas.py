# Thomas Hall
# 11/23/2026
# P4HW1 - Score Average with Loops (CTI-110-2901)
# This program asks how many scores to enter, collects them with a loop
# (rejecting any score outside 0-100), drops the lowest score, and displays
# the lowest score, the modified list, the average, and the letter grade.

# PSEUDOCODE
# 1. Ask the user how many scores they want to enter
# 2. Create an empty list called scores
# 3. Repeat once for each score (for loop):
#       a. Ask for the score
#       b. While the score is less than 0 or more than 100 (while loop):
#             tell the user it is invalid and ask for the score again
#       c. Add the valid score to the scores list
# 4. Find the lowest score and remove it from the list
# 5. Calculate the average of the scores left in the list
# 6. Determine the letter grade for the average:
#       90+ = A, 80+ = B, 70+ = C, 60+ = D, otherwise F
# 7. Display the lowest score, the modified list, the average, and the grade

# Step 1: how many scores
num_scores = int(input("How many scores do you want to enter? "))
print()

# Step 2: empty list to hold the valid scores
scores = []

# Step 3: collect the scores
for number in range(1, num_scores + 1):
    score = float(input(f"Enter score #{number}: "))

    # keep asking until the score is valid
    while score < 0 or score > 100:
        print()
        print("INVALID Score entered!!!!")
        print("Score should be between 0 and 100")
        score = float(input(f"Enter score #{number} again: "))

    scores.append(score)

print()
print()

# Steps 4-6: calculate the results (needs at least 2 scores to drop one)
if len(scores) < 2:
    print("You need to enter at least 2 scores.")
else:
    lowest = min(scores)
    scores.remove(lowest)
    average = sum(scores) / len(scores)

    if average >= 90:
        letter = "A"
    elif average >= 80:
        letter = "B"
    elif average >= 70:
        letter = "C"
    elif average >= 60:
        letter = "D"
    else:
        letter = "F"

    # Step 7: display the results
    print("--------------Results-----------")
    print("Lowest Score  :", lowest)
    print("Modified List :", scores)
    print(f"Scores Average: {average:.2f}")
    print("Grade         :", letter)
    print("-" * 34)
