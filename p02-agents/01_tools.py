import json

from openai.types.chat import ChatCompletionToolParam
from openai.types.chat.chat_completion_message_param import ChatCompletionMessageParam

from llm import MODEL, client

POLICIES = {
    "AC-48213": {
        "holder": "Maria Souza",
        "type": "auto",
        "covers": ["collision", "theft"],
        "status": "active",
    },
    "AC-51077": {
        "holder": "João Pereira",
        "type": "home",
        "covers": ["fire", "flood", "burglary"],
        "status": "active",
    },
    "AC-60342": {
        "holder": "Ana Lima",
        "type": "auto",
        "covers": ["collision"],
        "status": "cancelled",
    },
}


def get_policy(policy_number: str) -> dict[str, str | list[str]]:
    policy = POLICIES.get(policy_number)
    if policy is None:
        return {"error": f"Policy not found by the policy number: {policy_number}"}
    return policy


TOOLS: list[ChatCompletionToolParam] = [
    {
        "type": "function",
        "function": {
            "name": "get_policy",
            "description": "Find an ACME policy by its policy number. Use it when the user asks about about a specific policy: coverage, holder, type or status.",
            "parameters": {
                "type": "object",
                "properties": {
                    "policy_number": {
                        "type": "string",
                        "description": "Policy number, format AC-12345",
                    },
                },
            },
        },
    }
]

messages: list[ChatCompletionMessageParam] = [
    {"role": "system", "content": "You are Acme Insurance support."},
    {"role": "user", "content": "What's covered on policy AC-48213?"},
]

MAX_STEPS = 6

for step in range(MAX_STEPS):
	resp = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
	msg = resp.choices[0].message

	if not msg.tool_calls:
		print(msg.content)
		break

	messages.append(msg)  # pyright: ignore[reportArgumentType]

	for call in msg.tool_calls:
		if call.type != "function":
			continue
		print(f"[step {step}] {call.function.name} ({call.function.arguments})")
		result = get_policy(**json.loads(call.function.arguments))
		messages.append({
			"role": "tool",
			"tool_call_id": call.id,
			"name": call.function.name, # pyright: ignore[reportArgumentType]
			"content": json.dumps(result)
		})
else:
	print("Stopped: hit max steps without a final answer")
