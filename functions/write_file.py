import os

from utils import get_full_path, is_dir_in_path


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        full_path, abs_path = get_full_path(working_directory, file_path)

        is_valid_target = is_dir_in_path(abs_path, full_path)
        if not is_valid_target:
            raise Exception(
                f'Cannot list "{file_path}" as it is outside the permitted working directory'
            )
        if os.path.isdir(full_path):
            raise Exception(f'Cannot write to "{file_path}" as it is a directory')

        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, mode="w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as error:
        return f"Error: {error}"
        
schema_write_file = {
            "type": "function",
            "function": {
                "name": "write_file",
                "description": "Write or overwrite files",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "file_path": {
                            "type": "string",
                            "description": "Path to the file",
                        },
                        "content": {
                            "type": "string",
                            "description": "Content to write to the file"
                        }
                    },
                },
            },
        }