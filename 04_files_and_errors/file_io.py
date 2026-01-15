# File I/O (Input/Output)
# File I/O lets you read from and write to files on your computer
# This is how programs save data permanently or load data from files

# WRITING TO A FILE
# 'with open()' is a special Python construct that safely opens and closes files
# "greeting.txt" is the name of the file we want to create/write to
# "w" means "write mode" - this creates a new file or overwrites an existing one
# 'as f' creates a variable 'f' that represents the file
with open("greeting.txt", "w") as f:
    # write() writes text to the file
    # This will create a file called "greeting.txt" with this text inside
    f.write("Hello from a file!")

# READING FROM A FILE
# "r" means "read mode" - this opens the file for reading
# The file must exist, or you'll get an error
with open("greeting.txt", "r") as f:
    # read() reads all the content from the file and stores it as a string
    content = f.read()
    # Now we can print what we read from the file
    print(content)

# Note: The 'with' statement automatically closes the file when done
# This is important - always close files when you're finished with them!
