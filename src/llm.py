from ollama import chat


def ask_llm(prompt: str, json_output: bool = False) -> str:
    params = {
        "model": "llama3.2",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    if json_output:
        params["format"] = "json"

    response = chat(**params)

    return response["message"]["content"]


if __name__ == "__main__":
    print(ask_llm("Say hello in one sentence."))