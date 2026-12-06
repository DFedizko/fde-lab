import os

from dotenv import load_dotenv
from openai import Omit, OpenAI, omit

from data.mails import ambiguous_email, clear_email

_ = load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL = "~recursive/flint-latest:free"

client = OpenAI(
	base_url=BASE_URL,
	api_key=OPENROUTER_API_KEY
)

def ask(prompt: str, temperature: float, max_tokens: int | Omit | None = omit) -> str | None:
	response = client.chat.completions.create(model=MODEL, messages=[{ "role": "user", "content": prompt }], temperature=temperature, max_tokens=max_tokens)
	reply = response.choices[0].message.content
	print(response.choices[0].finish_reason)
	print(response.usage)
	print(getattr(response.choices[0].message, "reasoning", None))
	return reply

prompt = "Suggest a name for an insurance claims chatbot. Reply with the name only"

for i in range(3):
	reply_without_temperature = ask(prompt=prompt, temperature=0)
	reply_with_temperature = ask(prompt=prompt, temperature=1.2)
	print(f"{i + 1}. Without temperature: {reply_without_temperature}")
	print(f"{i + 1}. With temperature: {reply_with_temperature}\n")

claim_email_prompt = "Replying with just one word, classify this short claim email as 'auto', 'home', 'health' or 'travel':"
clear_claim_email_prompt = f"{claim_email_prompt}{clear_email}"
ambiguous_claim_email_prompt = f"{claim_email_prompt} {ambiguous_email}"

for i in range(3):
	reply_for_clear_email = ask(prompt=clear_claim_email_prompt, temperature=0)
	reply_for_ambiguous_email = ask(prompt=ambiguous_claim_email_prompt, temperature=0)
	print(f"{i + 1}. Clear email classification: {reply_for_clear_email}")
	print(f"{i + 1}. Ambiguous email classification: {reply_for_ambiguous_email}")

short_reply = ask(prompt="Explain to me why the ants are in mundial war", temperature=0.3, max_tokens=10)
print(short_reply)
