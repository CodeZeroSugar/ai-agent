import os
from functions.config import *
from google import genai
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns file content from the specified file path truncated to the configured character limit, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to get file content from, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    absolute_working_dir = os.path.abspath(working_directory)
    absolute_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not absolute_file_path.startswith(absolute_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(absolute_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(absolute_file_path, "r") as f:
            file_content_string = f.read(CHARACTER_LIMIT)
            if len(file_content_string) >= CHARACTER_LIMIT:
                return f'{file_content_string}...File "{file_path}" truncated at {CHARACTER_LIMIT} characters'
            return file_content_string
            

    except Exception as e:
        return f'Error: {e}'


