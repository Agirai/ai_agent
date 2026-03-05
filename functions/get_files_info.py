import os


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
