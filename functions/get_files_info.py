import os
from google.genai import types


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"]
    ),
)

def get_files_info(working_directory, directory="."):
    try:
        working_directory_absolute = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_absolute, directory))
        valid_target_dir = os.path.commonpath([working_directory_absolute, target_dir]) == working_directory_absolute

        if valid_target_dir == False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir) == False:
            return f'Error: "{directory}" is not a directory'

        return "\n".join(map(lambda item: f"- {item}: filesize={os.path.getsize(target_dir + "/" + item)} bytes, is_dir={os.path.isdir(target_dir + "/" + item)}", os.listdir(target_dir)))
    except Exception as e:
        return f"Error: {e}"
