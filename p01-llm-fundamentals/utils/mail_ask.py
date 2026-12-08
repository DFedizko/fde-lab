import os

from dotenv import load_dotenv
from openai import Omit, OpenAI, omit
from openai.types.chat.completion_create_params import ResponseFormat

_ = load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
BASE_URL = os.getenv("BASE_URL")
MODEL = "openai/gpt-oss-120b"

client = OpenAI(
    base_url=BASE_URL,
    api_key=GROQ_API_KEY,
)


def mail_ask(
    prompt: str, mail: str, temperature: float = 0, max_tokens: int | Omit | None = omit, response_format: ResponseFormat | Omit = omit
) -> str | None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": f"<email>\n{mail}\n</email>"},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
        response_format=response_format
    )
    return response.choices[0].message.content
