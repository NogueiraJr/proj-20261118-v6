import requests
import json
import sys
import time
from db_manager import setup_database, get_concept, log_interaction

# Ollama endpoint - using host.docker.internal to reach the host from inside container
OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
MODEL_NAME = "llama3.2:1b" # Light model for 4GB environments

def talk_to_ai(prompt):
    """Sends a prompt to the local Ollama instance."""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    
    try:
        # We use a longer timeout because local LLMs can be slow on CPU/small GPUs
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        return response.json().get("response", "No response found.")
    except requests.exceptions.ConnectionError:
        return "Connection Error: Is Ollama running on your host machine?"
    except Exception as e:
        return f"Error: {str(e)}"

def run_cli():
    print("="*40)
    print("  LLM FUNDAMENTALS: THE NEXT-TOKEN LAB")
    print("="*40)
    print("Type a concept (e.g., 'Attention') or ask anything.")
    print("(Type 'exit' to quit)\n")

    while True:
        user_input = input("Query > ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'q']:
            print("Goodbye!")
            break
            
        if not user_input:
            continue

        # 1. Check local SQLite "knowledge" first
        local_def = get_concept(user_input)
        
        if local_def:
            print(f"\n[Local Concept Found]: {local_def}")
            prompt = f"Building on the definition '{local_def}', explain why this is crucial for LLMs in simple terms."
        else:
            prompt = user_input

        # 2. Get AI explanation
        print("Thinking...", end="", flush=True)
        ai_response = talk_to_ai(prompt)
        
        # Visual flair: "Streaming" the output for didactic effect
        print("\r" + " " * 12 + "\r", end="") 
        for word in ai_response.split():
            print(word, end=" ", flush=True)
            time.sleep(0.05) # simulate human-like reading/generation speed
        print("\n")

        # 3. Log it
        log_interaction(user_input, ai_response)

if __name__ == "__main__":
    setup_database()
    run_cli()
