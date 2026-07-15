import os

from config import MAX_CHARS
from functions.get_files_info import build_path


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_path_to_working = os.path.abspath(working_directory)
        full_path = build_path(abs_path_to_working, file_path)
        valid_target_dir = (
            os.path.commonpath([abs_path_to_working, full_path]) == abs_path_to_working
        )

        if not valid_target_dir:
            raise Exception(
                f'Cannot list "{file_path}" as it is outside the permitted working directory'
            )
        if not os.path.isfile(full_path):
            raise Exception(
                f'File not found or is not a regular file: "{file_path}"'
            )

        with open(full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return file_content_string
    except Exception as error:
        return f"Error: {error}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read file contents",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file",
                },
            },
        },
    },
}