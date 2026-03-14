import json
from nlu.intent_classifier import classify_intent
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt

def evaluate_intent():

    with open("data/test_data.json") as f:
        data = json.load(f)

    test_data = data

    y_true = []
    y_pred = []

    for item in test_data:
        text = item["text"]
        actual = item["intent"]

        predicted = classify_intent(text)

        y_true.append(actual)
        y_pred.append(predicted)

        print("Sentence:", text)
        print("Actual:", actual)
        print("Predicted:", predicted)
        print()

    # Metrics
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, average="weighted", zero_division=0)
    recall = recall_score(y_true, y_pred, average="weighted", zero_division=0)
    f1 = f1_score(y_true, y_pred, average="weighted", zero_division=0)

    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)

    # Confusion Matrix
    labels = list(set(y_true))
    cm = confusion_matrix(y_true, y_pred, labels=labels)

    plt.figure()
    plt.imshow(cm)
    plt.title("Confusion Matrix")
    plt.colorbar()

    plt.xticks(range(len(labels)), labels, rotation=45)
    plt.yticks(range(len(labels)), labels)

    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    plt.tight_layout()

    # Important: return values for Streamlit
    return accuracy, precision, recall, f1, y_true, y_pred