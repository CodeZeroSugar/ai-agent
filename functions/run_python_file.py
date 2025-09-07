import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the specified python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The python file to execute, relative to the working directory.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    absolute_working_dir = os.path.abspath(working_directory)
    absolute_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not absolute_file_path.startswith(absolute_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(absolute_file_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_path.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        process = subprocess.run(args=["python3", absolute_file_path] + args, timeout=30, capture_output=True, cwd=absolute_working_dir)

        if process.returncode != 0:
            return f"STDOUT: {process.stdout}, STDERR: {process.stderr}, Process exited with {process.returncode}"
        
        if process == None:
            return f"No output produced."
        
        return f"STDOUT: {process.stdout}, STDERR: {process.stderr}"
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    