import requests
import json
import time


OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def load_template(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()

        return json.loads(response.text).get("response", "").strip()

    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get response from the model."


def save_results(results):
    with open("eval/results.md", "w", encoding="utf-8") as f:
        f.write("| Query # | Customer Query | Method | Response | Relevance | Coherence | Helpfulness |\n")
        f.write("|--------|----------------|--------|----------|------------|------------|--------------|\n")

        for row in results:
            f.write(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} |  |  |  |\n")



def main():

    # Load templates
    zero_template = load_template("prompts/zero_shot_template.txt")
    one_template = load_template("prompts/one_shot_template.txt")

    # 20 Queries (Step 2)
    queries = [
        "My discount code is not working at checkout",
        "How can I track my order?",
        "I am unable to login to my account",
        "My payment failed but money was deducted",
        "How do I return a product?",
        "I received a damaged product",
        "How long does shipping take?",
        "Can I cancel my order after placing it?",
        "What payment methods do you accept?",
        "I received the wrong item",
        "How do I update my delivery address?",
        "Is cash on delivery available?",
        "How do I contact customer support?",
        "Do you provide refunds?",
        "How to apply a coupon code?",
        "My order is delayed, what should I do?",
        "Can I exchange a product?",
        "Is there any warranty on products?",
        "How do I reset my account password?",
        "Do you offer international shipping?"
    ]

    results = []

    # Loop through queries
    for i, query in enumerate(queries, start=1):
        print(f"Processing Query {i}...")

        # ZERO-SHOT
        zero_prompt = zero_template.replace("{query}", query)
        zero_response = query_ollama(zero_prompt)

        # ONE-SHOT
        one_prompt = one_template.replace("{query}", query)
        one_response = query_ollama(one_prompt)

        # Store results
        results.append((i, query, "Zero-Shot", zero_response))
        results.append((i, query, "One-Shot", one_response))

        time.sleep(1)  # Prevent overload

    # Save to file
    save_results(results)

    print("✅ All results saved to eval/results.md")



if __name__ == "__main__":
    main()