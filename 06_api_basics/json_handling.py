# JSON Handling
# JSON (JavaScript Object Notation) is a popular format for storing and exchanging data
# It looks similar to Python dictionaries and is commonly used in APIs and web applications

# Import the built-in 'json' module to work with JSON data
import json

# This is a JSON string - it's text that looks like a dictionary
# JSON uses double quotes for strings (Python can use single or double)
person_json = '{"name": "Alice", "age": 25}'

# json.loads() converts a JSON string into a Python dictionary
# "loads" stands for "load string" - it loads JSON from a string
# Now 'person' is a regular Python dictionary we can use
person = json.loads(person_json)

# We can access the data just like any Python dictionary
print(f"Name: {person['name']}")

# You can also do the reverse: json.dumps() converts a Python dictionary to a JSON string
