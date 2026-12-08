from typing import Literal

from pydantic import BaseModel, Field, ValidationError

from data.mails import mails
from prompts.mail_prompts import STRUCTURED_LABEL_DEFINITIONS
from utils.mail_ask import mail_ask


class EmailClassification(BaseModel):
    reasoning: str
    label: Literal["claim", "issue", "question", "help", "not_support", "needs_review"]
    confidence: float = Field(ge=0, le=0.5, description="How sure you are, from 0 to 1")

def classify(mail: str) -> EmailClassification:
	prompt = STRUCTURED_LABEL_DEFINITIONS

	for attempt in range(2):
		raw = mail_ask(prompt=prompt, mail=mail, response_format={
			"type": "json_schema",
			"json_schema": {
				"name": "email_classification",
				"schema": EmailClassification.model_json_schema()
			}
		})
		if raw is None: raise ValueError("Model returned no content")

		try:
			return EmailClassification.model_validate_json(raw)
		except ValidationError as error:
			print(f"Attempot {attempt + 1} failed: {error}")
			prompt = STRUCTURED_LABEL_DEFINITIONS + f"\n\nYour previous answer was invalid:\n{error}\nFix it and answer again."

	raise ValueError("Model failed validation twice")

for mail in mails:
    reply = classify(mail)
    print(reply.model_dump_json(indent=2))
