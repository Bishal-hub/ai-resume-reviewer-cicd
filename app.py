import os                                          # Used to read environment variables
from fastapi import FastAPI, HTTPException         # Web framework and error handling
from pydantic import BaseModel                     # Defines expected JSON input structure
from google import genai                           # Google Gemini SDK

# Initialize the FastAPI application
app = FastAPI(title="AI Resume Reviewer")

# Define the structure of the JSON body the user sends
class ReviewRequest(BaseModel):
    resume_text: str                               # Plain text of the resume
    job_description: str                           # Plain text of the target job description

# Health check endpoint (used by Docker/monitoring to confirm the app is alive)
@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Main AI endpoint
@app.post("/analyze")
def analyze_resume(request: ReviewRequest):
    # Read the API key from the container's environment variable
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is missing")

    # Initialize the Gemini client using the API key
    client = genai.Client(api_key=api_key)

    # Craft a clear, focused prompt for ATS evaluation
    prompt = f"""
    Compare this resume against the job description.
    Return:
    1. Estimated ATS Match Score (0-100%)
    2. Top 3 missing keywords
    3. 2 concrete bullet-point improvements

    Job Description:
    {request.job_description}

    Resume:
    {request.resume_text}
    """

    try:
        # Call the fast, free-tier friendly Gemini Flash model
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
        )
        return {"feedback": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI analysis failed: {str(e)}")
