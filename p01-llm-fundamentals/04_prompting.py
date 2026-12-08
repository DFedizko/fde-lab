import os

from dotenv import load_dotenv
from openai import Omit, OpenAI, omit

from data.mails import mails
from prompts.mail_prompts import (
    explicit_rules,
    few_shot,
    label_definitions,
    one_liner,
    tags_around_data,
    think_first,
)

_ = load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL = "openai/gpt-oss-120b"

client = OpenAI(
    base_url=BASE_URL,
    api_key=GROQ_API_KEY,
)


def ask(
    prompt: str, temperature: float = 0, max_tokens: int | Omit | None = omit
) -> str | None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": prompt}],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content


for i in range(len(mails)):
    mail = mails[i]

    print("\nOne liner\n")
    print(ask(prompt=one_liner(mail)))

    print("\nExplicit rules\n")
    print(ask(prompt=explicit_rules(mail)))

    print("\nTags around the data\n")
    print(ask(prompt=tags_around_data(mail)))

    print("\nLabel definitions\n")
    print(ask(prompt=label_definitions(mail)))

    print("\nFew shot examples\n")
    print(ask(prompt=few_shot(mail)))

    print("\nThink first\n")
    print(ask(prompt=think_first(mail)))
