import os
import subprocess

from utils import get_full_path, is_dir_in_path


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        full_path, abs_path = get_full_path(working_directory, file_path)
        is_valid_target = is_dir_in_path(abs_path, full_path)
    
        if not is_valid_target:
            raise Exception(
                f'Cannot execute "{file_path}" as it is outside the permitted working directory'
            )
        if not os.path.isfile(full_path):
            raise Exception(f'"{file_path}" does not exist or is not a regular file')
            
        if not file_path.endswith('.py'):
            raise Exception(f'"{file_path}" is not a Python file')

        command = ["python", full_path]
        if args:
            command.extend(args)

        process = subprocess.run(
            command, timeout=30,
            capture_output=True,
            text=True,
            cwd=working_directory
        )

        command_run_result = ''
        if process.returncode < 0:
            command_run_result += f"Process exited with code {process.returncode}"
            
        if not process.stdout and not process.stderr:
            command_run_result += "No output produced"

        command_run_result += f'STDOUT: {process.stdout}'
        command_run_result += f'STDERR: {process.stderr}'
        
        return command_run_result
        
    except Exception as error:
        return f"Error: executing Python file: {error}"
        
        
        
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute Python files with optional arguments",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file",
                },
                "args": {
                    "type": "array",
                    "description": "Optional arguments for python file runner"
                }
            },
        },
    },
}