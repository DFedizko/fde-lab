from data.mails import mails
from prompts.mail_prompts import (
    EXPLICIT_RULES,
    FEW_SHOT,
    LABEL_DEFINITIONS,
    ONE_LINER,
    TAGS_AROUND_DATA,
    THINK_FIRST,
)
from utils.mail_ask import mail_ask

for mail in mails:
    print("\nOne liner\n")
    print(mail_ask(prompt=ONE_LINER, mail=mail))

    print("\nExplicit rules\n")
    print(mail_ask(prompt=EXPLICIT_RULES, mail=mail))

    print("\nTags around the data\n")
    print(mail_ask(prompt=TAGS_AROUND_DATA, mail=mail))

    print("\nLabel definitions\n")
    print(mail_ask(prompt=LABEL_DEFINITIONS, mail=mail))

    print("\nFew shot examples\n")
    print(mail_ask(prompt=FEW_SHOT, mail=mail))

    print("\nThink first\n")
    print(mail_ask(prompt=THINK_FIRST, mail=mail))
