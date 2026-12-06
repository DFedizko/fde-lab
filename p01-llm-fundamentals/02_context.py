import os
from typing import Literal, TypedDict

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # pyright: ignore[reportUnusedCallResult]

type Role = Literal["system", "user", "assistant"]
class Message(TypedDict):
	role: Role
	content: str | None

messages: list[Message] = [
	{ "role": "system", "content": "You are a English teacher" }
]

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("BASE_URL")

client = OpenAI(
	base_url=BASE_URL,
	api_key=OPENROUTER_API_KEY
)

while True:
	user_input = input('Write your message or say "exit" to exit:\n')
	if user_input.strip() == "exit":
		break

	messages.append({ "role": "user", "content": user_input })

	print("\nllm thinking...\n")
	
	response = client.chat.completions.create(model="~recursive/flint-latest:free", messages=messages)  # pyright: ignore[reportArgumentType]
	reply = response.choices[0].message.content
	messages.append({ "role": "assistant", "content": reply })

	print("bot:", reply)
	if response.usage: print(f"[prompt tokens: {response.usage.prompt_tokens}]")
