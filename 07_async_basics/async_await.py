# Async/Await (Asynchronous Programming)
# Async programming lets your code do multiple things at the same time
# Instead of waiting for one task to finish before starting another, tasks can run concurrently
# This is useful for tasks like downloading files, making API calls, or reading files

# Import the asyncio module - Python's built-in library for async programming
import asyncio

# 'async def' creates an asynchronous function (also called a "coroutine")
# Async functions can pause and resume, allowing other code to run while they wait
async def main():
    print("Hello")
    # 'await' pauses the function until the task completes
    # asyncio.sleep(1) waits for 1 second, but doesn't block other code from running
    # While waiting, Python can run other async functions
    await asyncio.sleep(1)
    print("World")

# asyncio.run() starts the async function and runs it to completion
# This is the entry point for async programs
asyncio.run(main())

# Why use async? If you had 10 files to download, async lets you start all 10 downloads
# at once instead of waiting for each one to finish before starting the next!
