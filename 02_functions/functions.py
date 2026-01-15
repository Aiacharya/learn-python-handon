# Functions
# Functions are reusable blocks of code that perform a specific task
# They help you avoid repeating the same code multiple times

# 'def' is short for "define" - it creates a new function
# 'greet' is the name of our function (you can name it anything)
# (name) is a parameter - it's like a variable that receives a value when the function is called
def greet(name):
    # 'return' sends a value back to whoever called the function
    # The f-string inserts the 'name' parameter into the greeting message
    return f"Hello, {name}!"

# To use a function, you "call" it by writing its name followed by parentheses
# "Bob" is an argument - it's the value we're passing to the 'name' parameter
# The function returns a value, which we store in the 'message' variable
message = greet("Bob")

# Now we can print the message that the function created
print(message)
