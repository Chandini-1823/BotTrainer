import json

from llm.llm_client import generate_response
from nlu.intent_classifier import classify_intent
from nlu.entity_extractor import extract_entities
from evaluation.evaluator import evaluate_intent


def test_llm():

    prompt = "What is Artificial Intelligence?"
    response = generate_response(prompt)

    print("\nLLM Test:-")
    print("Prompt:", prompt)
    print("Response:", response)


def test_single_sentence():

    print("\nSingle Sentence Test:-")

    text = input("Enter a sentence: ")

    intent = classify_intent(text)
    entities = extract_entities(text)

    print("\nUser Input:", text)
    print("Intent:", intent)

    print("Entities:")

    # Convert string entities to dictionary
    if isinstance(entities, str):
        try:
            entities = json.loads(entities)
        except:
            print("No entities found")
            return

    found = False

    for key, value in entities.items():
        if value != "":
            print(f"{key.capitalize()}: {value}")
            found = True

    if not found:
        print("No entities found")


def run_evaluation():

    print("\nDataset Evaluation:-")
    evaluate_intent()


def main():

    print("\nBotTrainer Menu")
    print("1. Test LLM")
    print("2. Test Single Sentence")
    print("3. Evaluate Dataset")

    choice = input("Enter your choice: ")

    if choice == "1":
        test_llm()

    elif choice == "2":
        test_single_sentence()

    elif choice == "3":
        run_evaluation()

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()