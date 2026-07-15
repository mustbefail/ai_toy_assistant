import os

from utils import build_path, get_full_path, is_dir_in_path


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        full_path, abs_path = get_full_path(working_directory, directory)
        is_valid_target = is_dir_in_path(abs_path, full_path)
        
        if not is_valid_target:
            raise Exception(
                f'Cannot list "{directory}" as it is outside the permitted working directory'
            )
        if not os.path.isdir(full_path):
            raise Exception(f'"{directory}" is not a directory')

        dir_content = os.listdir(full_path)
        content_info: list[str] = []

        for name in dir_content:
            item_path = build_path(full_path, name)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)

            content_info.append(dirinfo_format(name, size, is_dir))

        return "\n".join(content_info)
    except Exception as error:
        return f"Error: {error}"


def dirinfo_format(name: str, size: int, is_dir: bool) -> str:
    return f"- {name}: file_size={size} bytes, is_dir={is_dir}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
