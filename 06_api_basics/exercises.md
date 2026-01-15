# Exercises: API Basics

### Easy

1.  **Parse Local JSON:** Create a JSON string with some data (e.g., a person's name and city). Use the `json` module to parse it into a Python dictionary and print one of the values.

2.  **Check API Status:** Use the `requests` library to make a GET request to `https://api.publicapis.org/health`. Check if the `status_code` is 200 and print a success message.

### Medium

3.  **Fetch a Joke:** Use the Public Joke API (`https://official-joke-api.appspot.com/random_joke`) to fetch a random joke. Print the "setup" and then the "punchline".

4.  **GitHub User Info:** Get a specific GitHub user's information (e.g., `https://api.github.com/users/octocat`). Parse the JSON response and print their name and number of public repositories.

### Optional Challenge

5.  **Query Parameters:** Use the `https://jsonplaceholder.typicode.com/posts` API. Write a script that fetches only the posts belonging to `userId` 1 by using query parameters in the URL. (Hint: The URL should look like `.../posts?userId=1`). Iterate through the results and print each post's title.
