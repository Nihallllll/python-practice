from pydantic import BaseModel, Field, field_validator

class LLMRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=2000)
    model: str = Field(default="gpt-4")
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    
    @field_validator('prompt')
    @classmethod
    def validate_prompt(cls, v):
        if not v.strip():
            raise ValueError("Prompt cannot be blank")
        return v.strip()

# Validate on creation
try:
    req = LLMRequest(prompt="", temperature=3.0)
except Exception as e:
    print(e)  # Shows validation errors

# Valid
req = LLMRequest(prompt="What is AI?")
print(req.model_dump())  # Convert to dict
print(req.model_dump_json())  # Convert to JSON
