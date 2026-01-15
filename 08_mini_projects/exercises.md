# Exercises: Mini-Projects

### Easy

1.  **Extend the Calculator:** Add support for exponentiation (`**`) to the `cli_calculator.py` script.

2.  **Create Test Files:** Write a separate script that creates a few empty `.tmp` and `.log` files in the project directory to test the `file_cleaner.py` script.

### Medium

3.  **Selective File Cleaner:** Modify `file_cleaner.py` to only remove files with a specific extension provided as a command-line argument. For example, running `python file_cleaner.py .tmp` should only delete `.tmp` files.

4.  **Calculator Input Loop:** Modify the CLI calculator to repeatedly ask for input in a loop, so the user can perform multiple calculations without restarting the script. Add a command (e.g., `quit`) to exit the loop.

### Optional Challenge

5.  **Clean by Age:** Modify the file cleaner to only remove files that are older than 24 hours. You will need to use the `os` and `time` modules to get file modification times.
