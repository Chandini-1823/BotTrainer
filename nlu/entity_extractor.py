from llm.llm_client import generate_response

def extract_entities(text):

    prompt = f"""
You are an information extraction system.

Extract entities from the sentence below.

Sentence: {text}

Return ONLY a valid JSON object in this format:

{{
  "source": "",
  "destination": "",
  "date": ""
}}

Do not include explanations.
Do not include markdown.
Return only JSON.
"""

    entities = generate_response(prompt)

    return entities