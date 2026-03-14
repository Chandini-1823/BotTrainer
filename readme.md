# Project Title:
 BotTrainer – LLM Based NLU Model Trainer & Evaluator

## Project Description

  BotTrainer is an AI-based Natural Language Understanding (NLU) system that
  analyzes user sentences to detect intent and extract important entities.

  This system helps in building intelligent chatbots by understanding
  user requests and evaluating model performance.

## Features

 -Intent Classification
 -Entity Extraction
 -Interactive Web Interface
 -Chat History
 -Model Evaluation
 -Accuracy, Precision, Recall, F1 Score
 -Confusion Matrix Visualization

## Technologies Used

 -Python
 -Streamlit
 -Scikit-learn
 -Matplotlib
 -JSON
 -LLM based processing

## Project Structure

   Bottrainer/
   │
   ├── app.py
   ├── main.py
   ├── requirements.txt
   ├── README.md
   │
   ├── data/
   │   ├── intents.json
   │   └── test_data.json
   │
   ├── llm/
   │   ├── llm_client.py
   │   └── prompt_templates.py
   │
   ├── nlu/
   │   ├── intent_classifier.py
   │   └── entity_extractor.py
   │
   ├── evaluation/
   │   └── evaluator.py
   │
   ├── tests/
   │   └── test_ollama.py


## How to Run the Project

   1. Clone or download the project

   2. Install required libraries
 
      ```bash
        pip install -r requirements.txt

   3. Run the Streamlit application

      ```bash
        streamlit run app.py

  4.  Open the browser 
     
## demo
   The application provides an interactive interface where users can:

   - Enter a sentence
   - Detect user intent
   - Extract entities like source, destination, and date
   - Evaluate model performance using metrics and confusion matrix

## Application Interface

  ## Main UI

    ![Main UI](screenshots/main_ui.png)

  ## Intent & Entity Detection

    ![Analyze Result](screenshots/result.png)

  ### Model Evaluation

    ![Evaluation](screenshots/evaluation.png)

  ### Confusion Matrix

    ![Confusion Matrix](screenshots/confusion_matrix.png)

## Feature improvements

  -Support more intents

  -Improve entity extraction accuracy

  -Integrate with real chatbot systems

  -Deploy the application online

## Author

  Chandini Boya

  This project was developed as part of learning LLM-based NLU systems using Python and Streamlit.