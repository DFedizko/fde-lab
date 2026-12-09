import os
import time

import tiktoken
from dotenv import load_dotenv
from openai import OpenAI

_ = load_dotenv()

BASE_URL = os.getenv("BASE_URL")
API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"

encoding = tiktoken.get_encoding("o200k_base")

client = OpenAI(
	base_url=BASE_URL,
	api_key=API_KEY
)

start = time.perf_counter()
stream = client.chat.completions.create(
	model=MODEL,
	messages=[{"role": "user", "content": "Explain how car insurance claims work in 300 words"}],
	stream=True,
)

pieces: list[str] = []
first_token_at: float | None = None

for chunk in stream:
	text = chunk.choices[0].delta.content
	if not text:
		continue

	if first_token_at is None:
		first_token_at = time.perf_counter()
		
	print(text, end="", flush=True)
	pieces.append(text)
end = time.perf_counter()

full_answer = "".join(pieces)
output_tokens = len(encoding.encode(full_answer))
tokens_per_second = output_tokens / (end - first_token_at) if first_token_at else 0
ttft = first_token_at - start if first_token_at else 0

print(f"\nTokens: {output_tokens}")
print(f"First token at (TTFT): {ttft:.2f}s")
print(f"Tokens per second: {tokens_per_second:.2f}s")
