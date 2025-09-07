from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

test_cases = [("calculator", "main.py"),
              ("calculator", "main.py", ["3 + 5"]),
              ("calculator", "tests.py"),
              ("calculator", "../main.py"),
              ("calculator", "nonexistent.py")]

def format_results(test_case, results):
    directory = test_case[1]
    header = f"Result for '{directory}' directory:"
    if directory == ".":
        header = "Result for current directory:"
    result_string = f"{header}\n{results}"
    return result_string

for case in test_cases:
    result = format_results(case, run_python_file(*case))
    print(result)
    
    


