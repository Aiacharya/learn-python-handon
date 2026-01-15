# Exercises: Async Basics

### Easy

1.  **Async Greeting:** Create an async function that prints "Starting..." then waits for 2 seconds using `asyncio.sleep(2)`, and finally prints "...Finished!".

### Medium

2.  **Concurrent Tasks:** Write a script that defines two simple async functions. One should print "Task A" every 1 second, and the other should print "Task B" every 2.5 seconds. Use `asyncio.gather` to run them concurrently for 5 seconds.

### Optional Challenge

3.  **Async API Call:** Modify the "Fetch a Joke" exercise from the `06_api_basics` module to be asynchronous. You will need an async-compatible HTTP library like `aiohttp`. Install it, and then create an async function to fetch the joke. This is a significant step up, so take your time!
