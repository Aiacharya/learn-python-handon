# Loops
# Loops let you repeat code multiple times without writing it over and over

# FOR LOOP: Repeats code a specific number of times
# range(5) creates numbers from 0 to 4 (5 numbers total)
# 'i' is a variable that changes each time through the loop (0, 1, 2, 3, 4)
for i in range(5):
    # f"..." is an f-string - it lets you insert variables into text
    # {i + 1} calculates the value and inserts it into the string
    print(f"Loop {i + 1}")

# WHILE LOOP: Repeats code as long as a condition is True
# First, we create a variable to keep track of how many times we've looped
count = 0

# This loop continues as long as count is less than 3
while count < 3:
    print("Still counting...")
    # += means "add to" - this increases count by 1 each time
    # Without this, the loop would run forever!
    count += 1
