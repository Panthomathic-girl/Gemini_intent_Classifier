from pydantic import BaseModel

# Define Pydantic model for intent response with runtime validation
class IntentResponse(BaseModel):
    intent: str  # Will be validated against config.INTENTS at runtime (can add validator if needed)
    confidence: float  # Confidence score (0.0-1.0)
    explanation: str  # Brief explanation of the classification