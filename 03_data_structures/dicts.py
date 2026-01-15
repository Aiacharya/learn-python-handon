# Dictionaries
# Dictionaries store data in key-value pairs, like a real dictionary maps words to definitions
# They're also called "dicts" or "maps" in other programming languages

# This creates a dictionary with two key-value pairs
# "name" is a key, "John" is its value
# "age" is a key, 30 is its value
# Dictionaries use curly braces {} and colons : to separate keys from values
person = {"name": "John", "age": 30}

# You can add new key-value pairs using square brackets
# This adds "city" as a key with "New York" as its value
person["city"] = "New York"

# Print the entire dictionary
print(person)

# Access values by using their key in square brackets
# person['name'] gets the value associated with the "name" key
print(f"Name: {person['name']}")
