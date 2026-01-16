import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.abspath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
                return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_dir]

        if args != None:
            command.extend(args)
            print(type(args))
        
        process = subprocess.run(command, capture_output=True, text=True, timeout=30,cwd=working_dir_abs )
        return_string = ""
        if process.returncode != 0:
            return_string += f"Process exited with code {process.returncode}"
        if len(process.stdout) == 0 and len(process.stderr) == 0:
            return_string += "No output produced"
        else:
            return_string += f"STDOUT:{process.stdout} STDERR: {process.stderr}"
        return return_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file returns a output of that file as string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path",],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to the file from, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="arguments for the python file. Default value is None"
            )
        },
    ),
)