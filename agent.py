import json
from dotenv import load_dotenv
import google.generativeai as genai
import config  # Centralized configuration
from schema import IntentResponse  # Schema assigned/imported and used here
from gemini_classifier import google_response_function  # Import the dynamic function

# Re-export for convenience so other files (like gemini_classifier) can import from here
__all__ = ['IntentResponse', 'build_intent_prompt']

# Load environment variables and configure Gemini
load_dotenv()
genai.configure(api_key=config.API_KEY)

# Function to build the intent classification prompt (centralized here)
def build_intent_prompt(query: str) -> str:
    return f"""
You are an intent classifier for customer queries. Determine the intent based on the primary subject or action in the query, not just the entity mentioned.
Possible intents (choose exactly one): {', '.join(config.INTENTS)}.
- Use "Customer" for queries about customer processes, flows, or support.
- Use "Rajasthan Patrika" only for queries specifically about the entity itself (e.g., its app or services).
- Use "Other" for unclear or unrelated queries.

Output a JSON object with:
- "intent": one of the above
- "confidence": float between 0 and 1 (your estimate)
- "explanation": short reason (1 sentence)

No extra text, no markdown, no examples.
Query: {query}
"""

# --- Main Execution (Batch for Agent) ---
if __name__ == "__main__":
    # Initialize results list
    results = []
    
    # Process each sample query
    for query in config.SAMPLE_QUERIES:
        print(f"\nProcessing Query: {query}")
        
        # Construct task-specific prompt using the builder
        prompt = build_intent_prompt(query)
        
        # Call the dynamic google_response_function with prompt and model schema (schema assigned here)
        response = google_response_function(
            prompt=prompt,
            response_model=IntentResponse,  # Schema assigned/used from here
            model_name=config.DEFAULT_MODEL
        )
        
        print("Processed Response:")
        print(response)
        
        try:
            results.append({"query": query, "response": json.loads(response) if "error" not in response else {"error": json.loads(response)["error"]}})
        except json.JSONDecodeError:
            results.append({"query": query, "response": {"error": "Failed to parse JSON response"}})
    
    # Save results to file
    with open(config.OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved to {config.OUTPUT_FILE}")