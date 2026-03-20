# Setup Instructions

## 1. Install Ollama
Download and install from https://ollama.com

## 2. Pull Model
Run:
ollama pull llama3.2:3b

## 3. Start Ollama
ollama run llama3.2:3b

## 4. Setup Python Environment
python -m venv venv
venv\Scripts\activate

## 5. Install Dependencies
pip install requests

## 6. Run Chatbot
python chatbot.py

## 7. View Results
Open eval/results.md