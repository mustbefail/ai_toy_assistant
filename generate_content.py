from openai import Client

from call_function import available_functions, call_function

MAX_ITERATIONS = 20


def generate_content(client: Client, messages, args):

    response = client.chat.completions.create(
        model="deepseek/deepseek-v4-pro",
        messages=messages,
        tools=available_functions
    )
    if not response.usage:
        raise RuntimeError("API response appears to be malformed")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    messages.append(message)

    if not message.tool_calls:
        return message.content

    for tool_call in message.tool_calls:
        if tool_call.type != "function":
            continue
        result_message = call_function(tool_call, args.verbose)
        if not result_message.get("content"):
            raise RuntimeError(f"Empty function response for {tool_call.function.name}")
        if args.verbose:
            print(f"-> {result_message['content']}")
        messages.append(result_message)
    return None
