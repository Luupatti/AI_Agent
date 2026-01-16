import os
from google.genai import types
def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.abspath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        file_name = file_path.split("/")[-1]
        file_name_length = len(file_name)
        os.makedirs(target_dir[-file_name_length], exist_ok=True)
        with open(target_dir, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error:{e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="overwrites a files content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file path to the file from, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="text or code for the file"
            ),
        },
    ),
)