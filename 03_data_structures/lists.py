# Lists
# Lists are collections of items stored in a specific order
# They're like a shopping list - items are in a sequence and you can add, remove, or access them

# This creates a list called 'fruits' containing three strings
# Lists use square brackets [] and items are separated by commas
fruits = ["apple", "banana", "cherry"]

# append() adds a new item to the end of the list
fruits.append("orange")

# Print the entire list
print(fruits)

# Access individual items using their index (position in the list)
# IMPORTANT: Lists start counting at 0, not 1!
# fruits[0] is the first item, fruits[1] is the second, etc.
print(f"First fruit: {fruits[0]}")
