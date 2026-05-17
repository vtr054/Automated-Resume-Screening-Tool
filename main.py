import os
from src.ranker import rank_resumes

def main():
    print("=== Automated Resume Screening Tool (CLI) ===")
    
    # 1. Provide a dummy job description
    sample_jd = """
    We are looking for a Python Developer with experience in Data Science and Machine Learning.
    The ideal candidate should have strong skills in Python, pandas, scikit-learn, and NLP.
    Experience with FastAPI and Docker is a plus.
    """
    
    # 2. Check if there are resumes in the data/resumes folder
    resume_dir = "data/resumes"
    if not os.path.exists(resume_dir):
        os.makedirs(resume_dir)
        
    resume_files = [os.path.join(resume_dir, f) for f in os.listdir(resume_dir) if os.path.isfile(os.path.join(resume_dir, f))]
    
    if not resume_files:
        print(f"No resumes found in '{resume_dir}'.")
        print("Creating a dummy resume for testing...")
        
        # Create a dummy txt resume
        dummy_path = os.path.join(resume_dir, "john_doe_resume.txt")
        with open(dummy_path, "w") as f:
            f.write("John Doe\nPython Developer\nSkills: Python, Java, Machine Learning, pandas, FastAPI.\nExperience: 3 years building backend APIs.")
        
        resume_files = [dummy_path]
    
    print(f"Found {len(resume_files)} resume(s). Processing...")
    
    # 3. Process and Rank
    ranked_results, jd_skills = rank_resumes(resume_files, sample_jd)
    
    print("\n--- JOB DESCRIPTION SKILLS ---")
    print(", ".join(jd_skills))
    
    print("\n--- RANKING RESULTS ---")
    for i, result in enumerate(ranked_results, 1):
        print(f"{i}. {result['filename']} - Score: {result['final_score']}%")
        print(f"   Similarity: {result['similarity_score']}% | Skill Match: {result['skill_match_score']}%")
        print(f"   Skills Found: {', '.join(result['extracted_skills'])}")
        print(f"   Missing Skills: {', '.join(result['missing_skills'])}")
        print("-" * 30)

if __name__ == "__main__":
    main()
