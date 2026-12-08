from typing import Literal

from pydantic import BaseModel, Field

from data.mails import mails
from prompts.mail_prompts import LABEL_DEFINITIONS
from utils.mail_ask import mail_ask


class EmailClassification(BaseModel):
    label: Literal["claim", "issue", "question", "help", "not_support", "needs_review"]
    reasoning: str
    confidence: float = Field(ge=0, le=1, description="How sure you are, from 0 to 1")


for mail in mails:
    raw_reply = mail_ask(
        prompt=LABEL_DEFINITIONS,
        mail=mail,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "email_classification",
                "schema": EmailClassification.model_json_schema(),
            },
        },
    )
    parsed_reply = EmailClassification.model_validate_json(
        raw_reply if raw_reply else ""
    )
    print(parsed_reply.confidence)
    print(parsed_reply.model_dump_json(indent=2))
