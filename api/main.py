from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
import os
# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.orchestrator import ResearchOrchestrator

app = FastAPI(title="Autonomous Research Agent API")

class ResearchRequest(BaseModel):
    topic: str
    iterations: int = 1

class ResearchResponse(BaseModel):
    report: str
    status: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Autonomous Research Agent API"}

@app.post("/research", response_model=ResearchResponse)
async def perform_research(request: ResearchRequest):
    try:
        orchestrator = ResearchOrchestrator()
        report = orchestrator.run(request.topic, iterations=request.iterations)
        return ResearchResponse(report=report, status="success")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
