import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai
client = genai.Client(api_key=api_key)

from google.genai import types

import sys
import argparse


from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file

from functions.call_function import call_function

# -----------------------------program starts here------------------------------------ 

# detect verbose flag
verbose = "--verbose" in sys.argv

# build the user_prompt without the flag
args = [a for a in sys.argv[1:] if a != "--verbose"]
if not args:
    print("User did not provide prompt...")
    sys.exit(1)

user_prompt = " ".join(args)

messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
		schema_get_file_content,
		schema_run_python_file,
		schema_write_file,
    ]
)

for i in range(0, 20):
	try:
		handled_call = False
		response = client.models.generate_content(
			model='gemini-2.0-flash-001', 
			contents=messages,
			config=types.GenerateContentConfig(
				tools=[available_functions],
				system_instruction=system_prompt,
			),
		)

		last_candidate = None
		for candidate in response.candidates:
			last_candidate = candidate
			messages.append(candidate.content)

			for part in candidate.content.parts:
				if getattr(part, "function_call", None):
					function_call_part = part.function_call
					result_content = call_function(function_call_part, verbose=verbose)
					fr = result_content.parts[0].function_response
					
					if not fr or not fr.response:
						raise RuntimeError("Missing function response")
					
					messages.append(types.Content(role="user", parts=[types.Part(function_response=fr)]))
					
					if verbose:
						print(f"-> {fr.response}")
					handled_call = True
		
		if response.text and not handled_call:
			print(response.text)
			break
	
	except Exception as e:
		print(f"Error: {e}")
		break
		
if "--verbose" in user_prompt:
	print(f"User prompt: {user_prompt}")
	print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
	print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

