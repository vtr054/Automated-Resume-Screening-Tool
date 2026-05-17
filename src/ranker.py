from src.extractor import extract_text
from src.cleaner import clean_text
from src.skills_db import extract_skills
from src.matcher import calculate_similarity

def process_resume(resume_path, job_description_text, jd_skills):
    """
    End-to-end processing of a single resume.
    1. Extract text
    2. Clean text
    3. Extract skills
    4. Calculate Similarity
    5. Calculate Skill Match
    """
    # 1. Extract
    raw_text = extract_text(resume_path)
    if not raw_text:
        return None
        
    # 2. Clean
    cleaned_text = clean_text(raw_text)
    
    # 3. Skills
    resume_skills = extract_skills(cleaned_text)
    
    # 4. Similarity Score (TF-IDF)
    similarity_score = calculate_similarity(cleaned_text, clean_text(job_description_text))
    
    # 5. Skill Match Percentage
    # How many of the JD skills does this resume have?
    if not jd_skills:
        skill_match_score = 0
        missing_skills = []
    else:
        matched_skills = [skill for skill in jd_skills if skill in resume_skills]
        skill_match_score = round((len(matched_skills) / len(jd_skills)) * 100, 2)
        missing_skills = [skill for skill in jd_skills if skill not in resume_skills]
    
    # 6. Final Score (Weighted average: 60% Similarity, 40% Skill Match)
    final_score = round((similarity_score * 0.6) + (skill_match_score * 0.4), 2)
    
    return {
        "similarity_score": similarity_score,
        "skill_match_score": skill_match_score,
        "final_score": final_score,
        "extracted_skills": resume_skills,
        "missing_skills": missing_skills
    }

def rank_resumes(resume_paths, job_description_text):
    """
    Process and rank a list of resumes against a job description.
    """
    # Clean JD and extract required skills
    cleaned_jd = clean_text(job_description_text)
    jd_skills = extract_skills(cleaned_jd)
    
    results = []
    
    for path in resume_paths:
        resume_data = process_resume(path, job_description_text, jd_skills)
        if resume_data:
            import os
            resume_data["filename"] = os.path.basename(path)
            results.append(resume_data)
            
    # Sort by final_score descending
    ranked_results = sorted(results, key=lambda x: x["final_score"], reverse=True)
    
    return ranked_results, jd_skills
