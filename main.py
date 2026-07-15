import os
import sys

from dotenv import load_dotenv
from openai import OpenAI

from generate_content import generate_content
from prompts import system_prompt
from utils import args_parser

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)

if not api_key:
    raise RuntimeError("api_key env not found")

MAX_ITERS = 20


def main():
    args = args_parser()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    
    for _ in range(MAX_ITERS):
        try:
            result = generate_content(client, messages, args)
            if result:
                print("Final response:")
                print(result)
                return
        except Exception as e:
            print(f"Error in generate_content: {e}")
   
    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)



if __name__ == "__main__":
    main()
