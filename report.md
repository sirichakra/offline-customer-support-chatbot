# Offline Customer Support Chatbot Evaluation Report

## 1. Introduction
This project evaluates the performance of a locally running LLM (Llama 3.2 using Ollama) for customer support tasks. The goal is to compare zero-shot and one-shot prompting techniques.

## 2. Methodology
A total of 20 customer queries were created based on real-world e-commerce scenarios. Two prompting techniques were used:

- Zero-shot prompting (no example)
- One-shot prompting (one example included)

Each response was evaluated using three metrics:
- Relevance (1–5)
- Coherence (1–5)
- Helpfulness (1–5)

## 3. Results & Analysis

### Observations:
- One-shot prompting produced more structured and helpful responses.
- Zero-shot responses were sometimes vague and less detailed.
- One-shot responses followed the desired format better.

### Example:
Query: "How do I track my order?"
- Zero-shot: General answer
- One-shot: Clear and actionable steps

### Overall Comparison:
- One-shot performed better in most cases
- Zero-shot was faster but less accurate

(Add your average scores here if calculated)

## 4. Conclusion & Limitations

### Conclusion:
One-shot prompting is more effective for customer support tasks because it guides the model with an example.

### Limitations:
- Model runs slower on CPU
- Limited knowledge (no real-time data)
- Sometimes produces incorrect answers

### Future Improvements:
- Use larger models
- Add real-time data (RAG)
- Improve prompts further