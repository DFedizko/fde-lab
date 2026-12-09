import os

from dotenv import load_dotenv
from openai import OpenAI

_ = load_dotenv()

MODEL = "openai/gpt-oss-20b"
API_KEY = os.getenv("GROQ_API_KEY")
BASE_URL = os.getenv("BASE_URL")

client = OpenAI(
	api_key=API_KEY,
	base_url=BASE_URL
)
