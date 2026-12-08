import os

from dotenv import load_dotenv
from openai import Omit, OpenAI, omit

from data.mails import mails
from prompts.mail_prompts import (
    EXPLICIT_RULES,
    FEW_SHOT,
    LABEL_DEFINITIONS,
    ONE_LINER,
    TAGS_AROUND_DATA,
    THINK_FIRST,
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
    prompt: str, mail: str, temperature: float = 0, max_tokens: int | Omit | None = omit
) -> str | None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": f"<email>\n{mail}\n</email>"},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content


for mail in mails:
    print("\nOne liner\n")
    print(ask(prompt=ONE_LINER, mail=mail))

    print("\nExplicit rules\n")
    print(ask(prompt=EXPLICIT_RULES, mail=mail))

    print("\nTags around the data\n")
    print(ask(prompt=TAGS_AROUND_DATA, mail=mail))

    print("\nLabel definitions\n")
    print(ask(prompt=LABEL_DEFINITIONS, mail=mail))

    print("\nFew shot examples\n")
    print(ask(prompt=FEW_SHOT, mail=mail))

    print("\nThink first\n")
    print(ask(prompt=THINK_FIRST, mail=mail))
