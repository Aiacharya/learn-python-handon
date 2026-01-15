# CLI Calculator
# This is a command-line calculator that takes input from the terminal
# CLI stands for "Command Line Interface" - programs you run from the terminal

# Import sys to access command-line arguments (the words you type after the script name)
import sys

def main():
    # sys.argv is a list containing the command-line arguments
    # sys.argv[0] is the script name itself
    # sys.argv[1], sys.argv[2], etc. are the arguments you provide
    # We need exactly 3 arguments: number1, operator, number2 (plus the script name = 4 total)
    if len(sys.argv) != 4:
        # If the user didn't provide the right number of arguments, show usage instructions
        print("Usage: python cli_calculator.py <num1> <op> <num2>")
        return  # Exit the function early

    # Extract the three arguments: first number, operator, second number
    num1, op, num2 = sys.argv[1], sys.argv[2], sys.argv[3]
    
    # Try to convert the string arguments to numbers
    # float() converts text to a decimal number (supports decimals like 3.14)
    try:
        num1, num2 = float(num1), float(num2)
    except ValueError:
        # If the conversion fails (user typed something that's not a number), show an error
        print("Invalid numbers.")
        return  # Exit the function

    # Check which operator the user wants to use
    # == checks if two values are equal
    if op == "+":
        print(num1 + num2)
    elif op == "-":
        print(num1 - num2)
    elif op == "*":
        # * is used for multiplication (not x, because x could be a variable name)
        print(num1 * num2)
    elif op == "/":
        # Check for division by zero before dividing
        if num2 == 0:
            print("Cannot divide by zero.")
        else:
            print(num1 / num2)
    else:
        # If the operator isn't one of the supported ones, show an error
        print("Invalid operator.")

# This special check means: "only run main() if this script is executed directly"
# If someone imports this file as a module, main() won't run automatically
if __name__ == "__main__":
    main()
