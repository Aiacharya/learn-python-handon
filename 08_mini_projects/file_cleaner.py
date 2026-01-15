# File Cleaner
# This script finds and deletes temporary files (files ending in .tmp)
# Useful for cleaning up your directory from temporary files

# Import the 'os' module for operating system functions like listing and removing files
import os

def main():
    # os.listdir(".") gets a list of all files and folders in the current directory
    # "." means "current directory" (the folder where you run the script)
    # The for loop goes through each filename one by one
    for filename in os.listdir("."):
        # endswith() checks if a string ends with specific text
        # This checks if the filename ends with ".tmp"
        if filename.endswith(".tmp"):
            # os.remove() deletes the file
            # Be careful! This permanently deletes the file - it can't be undone
            os.remove(filename)
            # Print a message to confirm which file was deleted
            print(f"Removed: {filename}")

# This special check means: "only run main() if this script is executed directly"
# If someone imports this file as a module, main() won't run automatically
if __name__ == "__main__":
    main()
