import argparse
import os


def get_full_path(working_directory: str, target: str) -> tuple[str, str]:
    abs_path = os.path.abspath(working_directory)
    full_path = build_path(abs_path, target)

    return full_path, abs_path

def is_dir_in_path(abs_path: str, full_target_path: str):
    is_in_path = (
        os.path.commonpath([abs_path, full_target_path]) == abs_path
    )
    return is_in_path


def build_path(*args) -> str:
    return os.path.normpath(os.path.join(*args))

def args_parser():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()
