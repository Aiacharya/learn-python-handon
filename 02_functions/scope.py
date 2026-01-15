# Scope
# Scope determines where variables can be accessed in your code
# There are two main types: global scope and local scope

# GLOBAL SCOPE: Variables defined outside functions
# This variable can be accessed from anywhere in the file
x = 10  # Global scope

# LOCAL SCOPE: Variables defined inside functions
def my_function():
    # This variable only exists inside this function
    # It cannot be accessed from outside the function
    y = 5  # Local scope
    
    # Inside the function, we can access:
    # - Global variables (like x)
    # - Local variables (like y)
    print(f"Inside function: x = {x}, y = {y}")

# Call the function to see it in action
my_function()

# Outside the function, we can only access global variables
# If we tried to print(y) here, we'd get an error because y doesn't exist here
print(f"Outside function: x = {x}")
