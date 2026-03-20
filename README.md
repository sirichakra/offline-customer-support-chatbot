# Offline Customer Support Chatbot using Ollama & Llama 3.2

## Project Overview

This project implements a fully offline customer support chatbot for an e-commerce store using **Ollama** and the **Llama 3.2 (3B)** language model. The chatbot processes customer queries locally without sending any data to external APIs, ensuring privacy and eliminating API costs.

The main objective is to compare two prompt engineering techniques:

* **Zero-shot prompting**
* **One-shot prompting**

and evaluate their effectiveness in generating accurate and helpful responses.

## Objectives

* Build a chatbot that runs completely offline
* Integrate Python with Ollama API
* Apply prompt engineering techniques
* Evaluate model performance using structured metrics

## Key Concepts

* **LLM (Large Language Model):** Generates human-like responses
* **Ollama:** Runs LLMs locally on your machine
* **Prompt Engineering:** Designing effective inputs for better outputs
* **Zero-shot Prompting:** No examples given
* **One-shot Prompting:** One example included to guide the model

## Project Structure

```
offline-chatbot/
│
├── chatbot.py
├── README.md
├── setup.md
├── report.md
│
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
│
└── eval/
    └── results.md
```

## System Architecture

```
User Query → Python Script → Ollama API → Llama 3.2 Model → Response → Saved to File
```


## Setup Instructions

### 1. Install Ollama

Download from: https://ollama.com

### 2. Pull the Model

```
ollama pull llama3.2:3b
```

### 3. Run Ollama

```
ollama run llama3.2:3b
```

### 4. Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 5. Install Dependencies

```
pip install requests
```

### 6. Run the Chatbot

```
python chatbot.py
```

### 7. View Results

Open:

```
eval/results.md
```

## Prompt Templates

### Zero-shot Template

* Provides role and instructions
* No example given

### One-shot Template

* Includes one example query-response pair
* Helps guide model behavior


## Evaluation Metrics

Each response is evaluated using:

| Metric      | Description                             |
| ----------- | --------------------------------------- |
| Relevance   | How well the response answers the query |
| Coherence   | Clarity and readability                 |
| Helpfulness | Practical usefulness of the response    |

Scores range from **1 to 5**.


## Results Summary

* One-shot prompting produced **more structured and accurate responses**
* Zero-shot responses were sometimes **less detailed or vague**
* One-shot consistently scored higher in:

  * Relevance
  * Helpfulness


## Comparison: Zero-shot vs One-shot

| Feature     | Zero-shot | One-shot |
| ----------- | --------- | -------- |
| Accuracy    | Medium    | High     |
| Structure   | Moderate  | Strong   |
| Helpfulness | Medium    | High     |


## Limitations

* Slower performance on CPU
* Limited knowledge (no real-time data)
* Possible hallucinations


## Conclusion

This project demonstrates that **local LLMs can effectively handle customer support tasks**, and **one-shot prompting significantly improves response quality** compared to zero-shot prompting.
