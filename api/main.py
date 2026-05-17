from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import os
import shutil
from pydantic import BaseModel

from src.ranker import rank_resumes

app = FastAPI(title="Automated Resume Screening API", version="1.0.0")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Ensure data directories exist
os.makedirs("data/resumes", exist_ok=True)

class RankingResponse(BaseModel):
    filename: str
    similarity_score: float
    skill_match_score: float
    final_score: float
    extracted_skills: List[str]
    missing_skills: List[str]

@app.get("/")
def read_root():
    return {"message": "Welcome to the Automated Resume Screening API"}

@app.post("/api/rank", response_model=dict)
async def rank_candidates(
    job_description: str = Form(...),
    files: List[UploadFile] = File(...)
):
    if not files:
        raise HTTPException(status_code=400, detail="No resumes uploaded.")
    
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="Job description cannot be empty.")
    
    saved_paths = []
    
    # Save uploaded files temporarily
    for file in files:
        file_path = f"data/resumes/{file.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_paths.append(file_path)
        
    try:
        # Process and rank
        ranked_results, jd_skills = rank_resumes(saved_paths, job_description)
        
        # Clean up uploaded files (optional, we keep them for now)
        # for path in saved_paths:
        #     os.remove(path)
            
        return {
            "job_description_skills": jd_skills,
            "results": ranked_results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
