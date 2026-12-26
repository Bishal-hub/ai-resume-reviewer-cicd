from fastapi.testclient import TestClient          # Lets us test API routes without starting a server
from app import app                                # Import the FastAPI app

client = TestClient(app)                           # Create a test client

def test_health_check():
    response = client.get("/health")               # Send a GET request to /health
    assert response.status_code == 200             # Verify HTTP 200 OK
    assert response.json() == {"status": "healthy"} # Verify expected JSON response
