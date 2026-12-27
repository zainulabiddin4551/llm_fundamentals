import os

from dotenv import load_dotenv
from litellm import completion


load_dotenv()

messages = []

while True:
    prompt = input("Enter a prompt (or 'exit' to quit): ").strip()

    if prompt.lower() in {"exit", "quit"}:
        break

    if not prompt:
        continue

    messages.append({"role": "user", "content": prompt})

    response = completion(
        model="openai/gpt-oss-120b",
        messages=messages,
        api_key=os.getenv("OPEN_API_GROQ"),
    )

    answer = response.choices[0].message.content
    print(answer)
    messages.append({"role": "assistant", "content": answer})