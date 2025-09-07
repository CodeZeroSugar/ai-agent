import os
import types
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    full_path = os.path.abspath(os.path.join(working_directory, directory))
    working_path = os.path.abspath(working_directory)

    if not full_path.startswith(working_path):
        return f'   Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_path):
        return f'   Error: "{directory}" is not a directory'
    
    try:
        dir_list = os.listdir(full_path)

        formatted_list = []

        for entry in dir_list:
            entry_path = os.path.join(full_path, entry)
            formatted_entry = f" - {entry}: file_size={os.path.getsize(entry_path)}, is_dir={os.path.isdir(entry_path)}"
            formatted_list.append(formatted_entry)
    except Exception as e:
        return f"   Error: {e}"


    joined_formatted_list = "\n".join(formatted_list)
    
    return joined_formatted_list
    


