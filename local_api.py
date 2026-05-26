from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import instructor
from openai import OpenAI

app = FastAPI(title="Local Structured AI Extraction Service")

# 1. Define the rigid schema we want the AI to return
class UserProfile(BaseModel):
    name: str = Field(..., description="The full name of the person")
    age: Optional[int] = Field(None, description="The age if mentioned, otherwise null")
    programming_languages: List[str] = Field(default=[], description="List of programming languages they know")
    current_job_title: str = Field("Unemployed/Student", description="Current job title or status")

# 2. Patch the OpenAI client using Instructor to speak to local Ollama
client = instructor.from_openai(
    OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",  # Placeholder key required by the client, ignored by Ollama
    ),
    mode=instructor.Mode.JSON
)

# 3. Create a POST endpoint for data extraction
class TextPayload(BaseModel):
    text: str

@app.post("/extract-profile", response_model=UserProfile)
async def extract_profile(payload: TextPayload):
    try:
        # Call the local model with explicit formatting requirements
        structured_response = client.chat.completions.create(
            model="llama3.2",
            response_model=UserProfile,
            messages=[
                {
                    "role": "system", 
                    "content": (
                        "You are an expert data extraction engineer. Your task is to isolate specified fields "
                        "from unstructured text, logs, and tables, converting them cleanly into the requested schema types.\n\n"
                        "CRITICAL: Be aggressive when parsing numeric types from dense or unusual layouts (like '|| AGE: 41 ||'). "
                        "Strip away all surrounding symbols, white spaces, punctuation, and markers, extracting only the raw digit."
                    )
                },
                {"role": "user", "content": payload.text}
            ],
            max_retries=5  # Giving the small model a few more attempts to correct itself if needed
        )
        return structured_response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Health Check
@app.get("/health")
def health():
    return {"status": "healthy", "engine": "Ollama (llama3.2)"}