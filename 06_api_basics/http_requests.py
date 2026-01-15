# HTTP Requests
# HTTP requests let your program communicate with websites and APIs over the internet
# APIs (Application Programming Interfaces) are services that provide data or functionality

# First, we need to import the 'requests' library
# This is not built into Python, so you need to install it: pip install requests
import requests

# requests.get() sends a GET request to a URL (web address)
# GET is the most common type of HTTP request - it asks for data from a server
# This sends a request to GitHub's API and stores the response
response = requests.get("https://api.github.com")

# The response object contains information about what the server sent back
# status_code tells you if the request was successful
# Common codes: 200 = success, 404 = not found, 500 = server error
print(f"Status Code: {response.status_code}")

# You can also access the actual data with: response.text or response.json()
