import os
import subprocess


def run_python_file(working_directory, file_path, args=None):
    try:
        working_directory_absolute = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_directory_absolute, file_path))
        valid_target_dir = os.path.commonpath([working_directory_absolute, target_path]) == working_directory_absolute

        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_path) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if target_path.endswith(".py") == False:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        
        if args != None:
            command.extend(args)
            
        result = subprocess.run(
            command,
            cwd=working_directory_absolute,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        output_string_list = []
        if result.returncode != 0:
            output_string_list.append(f"Process exited with code {result.returncode}")
        
        if result.stdout == "" and result.stderr == "":
            output_string_list.append("No output produced")
        else:
            output_string_list.append(f"STDOUT: {result.stdout}")
            output_string_list.append(f"STDERR: {result.stderr}")
        
        return "\n".join(output_string_list)
    except Exception as e:
        return f"Error: executing Python file: {e}"
