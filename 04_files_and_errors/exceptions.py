# Exceptions (Error Handling)
# Sometimes code can cause errors (like dividing by zero)
# Exception handling lets you catch and handle these errors gracefully
# Instead of crashing, your program can show a helpful message and continue

# The 'try' block contains code that might cause an error
try:
    # This will cause a ZeroDivisionError because you can't divide by zero
    result = 10 / 0
# The 'except' block catches specific types of errors
# ZeroDivisionError is the type of error that occurs when dividing by zero
except ZeroDivisionError:
    # This code runs if a ZeroDivisionError occurs
    # Instead of crashing, we print a helpful message
    print("Cannot divide by zero!")
# The 'finally' block always runs, whether an error occurred or not
# It's useful for cleanup code that must run no matter what
finally:
    print("Execution finished.")
