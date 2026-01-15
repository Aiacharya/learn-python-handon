# Sets
# Sets are collections of unique items - no duplicates allowed!
# They're useful when you want to store items without worrying about duplicates

# This creates a set with numbers
# Notice we have 3 twice, but sets automatically remove duplicates
# Sets use curly braces {} like dictionaries, but without colons
numbers = {1, 2, 3, 3, 4}  # The duplicate 3 will be removed

# add() adds a new item to the set
# If you try to add a duplicate, it won't create a second copy
numbers.add(5)

# Print the set - notice there's only one 3, not two
# Also note: sets don't maintain order like lists do
print(numbers)
