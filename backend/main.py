# Main entry point for the Healthcare AI Agent backend

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from .agents.orchestrator import orchestrate_healthcare_assessment

app = FastAPI(
    title="Healthcare AI Agent API",
    description="A multi-agent healthcare assessment system",
    version="1.0.0"
)

class DiagnosisRequest(BaseModel):
    query: str

class DiagnosisResponse(BaseModel):
    user_query: str
    extracted_symptoms: list[str]
    possible_diseases: list[str]
    risk_level: str
    treatment_recommendations: dict
    disclaimer: str

@app.post("/diagnose", response_model=DiagnosisResponse)
async def diagnose(request: DiagnosisRequest):
    """
    Endpoint for healthcare diagnosis using multi-agent pipeline.

    Accepts a user query describing symptoms and returns a comprehensive assessment.
    """
    try:
        # Call the orchestrator to process the healthcare assessment
        assessment = orchestrate_healthcare_assessment(request.query)

        # Return the assessment as a structured response
        return DiagnosisResponse(**assessment)

    except Exception as e:
        # Handle any errors that occur during processing
        raise HTTPException(status_code=500, detail=f"Error processing diagnosis: {str(e)}")

@app.get("/")
async def root():
    """
    Root endpoint with API information.
    """
    return {
        "message": "Healthcare AI Agent API",
        "version": "1.0.0",
        "endpoints": {
            "POST /diagnose": "Submit a health query for assessment"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)