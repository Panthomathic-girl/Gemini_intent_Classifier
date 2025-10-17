import json
from typing import Type
import google.generativeai as genai
from pydantic import BaseModel, ValidationError
from dotenv import load_dotenv
import config  # For main execution

# --- Functions ---
def get_google_response(prompt: str, model_name: str = "gemini-2.5-flash", temperature: float = 0.7) -> str:
    try:
        # Initialize model with the specified name
        model = genai.GenerativeModel(model_name)
        
        # Configure generation parameters
        generation_config = genai.types.GenerationConfig(
            temperature=temperature,
            max_output_tokens=2048,
            top_p=0.8,
            top_k=40
        )
        
        # Generate content with the configured settings
        response = model.generate_content(
            prompt,
            generation_config=generation_config
        )
        
        # Return the raw text, handling potential None cases
        return response.text.strip() if response and response.text else "No response generated."
    
    except Exception as e:
        return f"Error while generating response: {e}"

def google_response_function(
    prompt: str,
    response_model: Type[BaseModel],
    model_name: str = "gemini-2.5-flash",
    temperature: float = 0.7
) -> str:
    try:
        # Generate raw response
        response_text = get_google_response(prompt, model_name, temperature)
        print("Raw Gemini Response:", response_text)  # Debug output
        
        # Check for error in response
        if "Error" in response_text:
            raise ValueError(response_text)
        
        # Attempt to parse the raw text as JSON
        try:
            data = json.loads(response_text)
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON response: {response_text}")
        
        # Validate against the provided response_model schema
        validated_response = response_model(**data)
        return validated_response.model_dump_json(indent=2)
    
    except (ValueError, json.JSONDecodeError, ValidationError) as e:
        print(f"Validation Error: {e}")
        return json.dumps({"error": str(e)}, indent=2)
    except Exception as e:
        print(f"API Error: {e}")
        return json.dumps({"error": str(e)}, indent=2)

# --- Main Execution ---
if __name__ == "__main__":
    # Load env and configure for standalone run
    load_dotenv()
    genai.configure(api_key=config.API_KEY)
    
    # Import from agent: prompt builder and schema (schema and prompt handled/assigned in agent)
    from agent import build_intent_prompt, IntentResponse
    
    # Sample query for test
    query = "what is the customer flow?"
    
    # Build prompt using agent's function
    prompt = build_intent_prompt(query)
    
    # Use schema from agent
    result = google_response_function(
        prompt=prompt,
        response_model=IntentResponse,  # Schema assigned from agent
        model_name=config.DEFAULT_MODEL
    )
    print("Final Result:", result)