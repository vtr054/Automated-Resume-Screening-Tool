# A predefined list of skills relevant to tech roles
# In a real-world scenario, this could be stored in a database or extracted dynamically using NER (spaCy)

INDUSTRY_SKILLS = [
    # Programming Languages
    "python", "java", "c++", "c#", "javascript", "typescript", "ruby", "golang", "php", "swift", "kotlin", "r", "scala",
    
    # Data Science & Machine Learning
    "machine learning", "deep learning", "nlp", "natural language processing", "computer vision", 
    "tensorflow", "keras", "pytorch", "scikit-learn", "pandas", "numpy", "matplotlib", "seaborn",
    "data analysis", "data mining", "statistics", "predictive modeling", "llm", "generative ai",
    
    # Backend & Frameworks
    "django", "flask", "fastapi", "node.js", "express.js", "spring boot", "ruby on rails",
    
    # Frontend & UI
    "react", "angular", "vue.js", "next.js", "html", "css", "tailwind", "bootstrap",
    
    # Cloud & DevOps
    "aws", "amazon web services", "azure", "gcp", "google cloud", "docker", "kubernetes",
    "ci/cd", "jenkins", "github actions", "terraform", "ansible", "linux", "bash",
    
    # Databases
    "sql", "mysql", "postgresql", "mongodb", "redis", "elasticsearch", "cassandra", "nosql",
    
    # Other Tools & Concepts
    "git", "github", "agile", "scrum", "rest api", "graphql", "microservices", "automation", "testing"
]

def extract_skills(text):
    """
    Extracts skills from the text by matching against the predefined INDUSTRY_SKILLS list.
    """
    text = text.lower()
    found_skills = set()
    
    for skill in INDUSTRY_SKILLS:
        # Using word boundaries to avoid matching sub-words (e.g., matching 'r' in 'word')
        # \b doesn't work well with special characters like ++ or # so we do a simple check for them
        if skill in ["c++", "c#"]:
            if skill in text:
                found_skills.add(skill)
        else:
            import re
            pattern = r'\b' + re.escape(skill) + r'\b'
            if re.search(pattern, text):
                found_skills.add(skill)
                
    return list(found_skills)
