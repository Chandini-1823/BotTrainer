import json
from llm.llm_client import generate_response
from llm.prompt_templates import intent_prompt

def classify_intent(text):

    with open("data/intents.json") as f:
        data = json.load(f)

    intent_list = [i["intent"] for i in data["intents"]]

    prompt = intent_prompt(text, intent_list)

    intent = generate_response(prompt)

    intent = intent.lower().strip()

    for i in intent_list:
        if i in intent:
            return i

    return intent