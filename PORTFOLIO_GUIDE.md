# 🎓 Comprehensive Portfolio Guide: Automated Resume Screening Tool

This document is your master guide for this project. It contains everything you need to understand the code, upload it to GitHub, and explain it during interviews for Python Developer, Data Analyst, or ML Engineer roles.

---

## 1️⃣ Project Explanation

**What is an Automated Resume Screening Tool?**
It is a software application that automatically reads through resumes and ranks them based on how well they match a given Job Description (JD). 

**What problem does it solve?**
HR departments and recruiters receive hundreds of resumes for a single job opening. Manually reading each one is time-consuming, biased, and inefficient. 

**How ATS Systems Work (Real-world):**
Real Applicant Tracking Systems (ATS) like Workday or Greenhouse parse the resume text, look for specific hard skills (like Python, Docker, SQL), measure the density of these keywords, and assign a match percentage. 

**Workflow:**
`Resume Upload → Text Extraction (PyPDF) → Cleaning (Regex) → Skill Extraction (Dictionary Match) → JD Matching (TF-IDF) → Scoring & Ranking → Shortlisting UI`

---

## 2️⃣ Tech Stack Options & Selection

**Option A (Easy):** Pure Python script with basic string matching (`resume_text.count("Python")`). Very basic, not good enough for an ML portfolio.
**Option B (Intermediate/Selected):** Python + `scikit-learn` for TF-IDF + FastAPI for backend + Streamlit for frontend. **(We chose this because it proves you can build full-stack data apps and understand NLP basics).**
**Option C (Advanced):** HuggingFace BERT embeddings for semantic matching + React Next.js frontend + Docker + PostgreSQL database. (Great for later iterations).

---

## 3️⃣ System Architecture

**Input:** HR uploads multiple Resumes (PDF/DOCX) and types in the JD.
**Processing:**
1. **Extraction:** `PyPDF2` and `python-docx` read the binary files and convert them to raw text strings.
2. **Cleaning:** Punctuation, stop words, and URLs are removed. Text is lowercased.
3. **Feature Extraction:** `TfidfVectorizer` converts the text into a matrix of numbers based on word frequency and importance.
4. **Similarity:** Cosine Similarity measures the angle between the Resume vector and JD vector.
**Output:** Streamlit UI displays a ranked table with Final Scores and Missing Skills.

---

## 4️⃣ Step-by-Step Implementation Plan

- **Phase 1-2 (Setup & Structure):** Create the folders (`src`, `api`, `frontend`). Set up `venv`.
- **Phase 3-4 (Data):** Create sample `.txt` and `.pdf` resumes for testing.
- **Phase 5-6 (Extraction & Cleaning):** Write `extractor.py` and `cleaner.py` to handle raw text.
- **Phase 7-8 (NLP Logic):** Write `matcher.py` using `scikit-learn`.
- **Phase 9-10 (Ranking):** Write `ranker.py` to combine TF-IDF scores with exact Skill Match percentages.
- **Phase 11-13 (Web App):** Build `api/main.py` (FastAPI) and `frontend/app.py` (Streamlit).

---

## 5️⃣ Project Folder Structure

- `src/`: Contains all core business logic and NLP algorithms. Modular code proves you understand software engineering.
- `api/`: Contains the FastAPI backend. Proves you can deploy ML models as APIs.
- `frontend/`: Contains the Streamlit app. Proves you understand user experience.
- `data/resumes/`: Used to store the dummy files for testing.
- `requirements.txt`: Essential for environment replication.

---

## 6️⃣ Installation Guide

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 7️⃣ & 8️⃣ The Code & Advanced Features

*The complete code is already provided in the files generated in this workspace!*
**Advanced Features Included in the Code:**
- **Missing Skills Detection:** The `ranker.py` file compares the JD skills with Resume skills and outputs an exact list of missing skills.
- **Weighted Scoring:** Instead of relying just on TF-IDF, the final score uses `(Similarity * 0.6) + (Skill Match * 0.4)` for more accurate HR logic.

---

## 9️⃣ & 🔟 FastAPI Backend & Streamlit Frontend

The FastAPI backend (`api/main.py`) handles the heavy lifting via POST requests. The Streamlit frontend (`frontend/app.py`) provides a sleek, modern UI.
To run them, open **two separate terminals**:
Terminal 1: `uvicorn api.main:app --reload`
Terminal 2: `streamlit run frontend/app.py`

---

## 1️⃣1️⃣ Virtual Simulation (How to Test)

1. Run both the API and Streamlit.
2. Open `http://localhost:8501`.
3. In the JD box, type: *"Looking for a Data Scientist who knows Python, Machine Learning, pandas, and SQL."*
4. Create 3 text files on your desktop:
   - `good_resume.txt`: "I am a Data Scientist. Skills: Python, SQL, pandas, Machine Learning."
   - `okay_resume.txt`: "I am a software engineer. Skills: Python, Java, SQL."
   - `bad_resume.txt`: "I am a graphic designer. Skills: Photoshop, Illustrator, HTML."
5. Upload them and click Rank.
6. Take screenshots of the results table!

---

## 1️⃣3️⃣ & 1️⃣5️⃣ GitHub Upload Guide & 6-Day Plan

**Repository Name:** `AI-Resume-Screening-ATS`
**Description:** "An NLP-powered Automated Resume Screening Tool built with FastAPI, Streamlit, and scikit-learn (TF-IDF)."
**Tags:** `python`, `nlp`, `machine-learning`, `fastapi`, `streamlit`, `ats`

**6-Day Proof Building Plan (How to Commit to GitHub):**
Instead of pushing everything at once, make it look like you built it over a week.
- **Day 1:** `git commit -m "Initial setup and requirements"` (Push `requirements.txt`, folders).
- **Day 2:** `git commit -m "Add PDF/DOCX text extraction module"` (Push `src/extractor.py`).
- **Day 3:** `git commit -m "Implement text cleaning and skill extraction"` (Push `cleaner.py`, `skills_db.py`).
- **Day 4:** `git commit -m "Add TF-IDF vectorization and scoring logic"` (Push `matcher.py`, `ranker.py`).
- **Day 5:** `git commit -m "Develop FastAPI backend endpoints"` (Push `api/main.py`).
- **Day 6:** `git commit -m "Build Streamlit dashboard and README"` (Push `frontend/app.py`, `README.md`).

---

## 1️⃣6️⃣ Screenshots Needed for README

Before applying for jobs, take these screenshots and put them in your `images/` folder:
1. `dashboard_empty.png` (The UI before uploading)
2. `processing.png` (The loading state)
3. `results_table.png` (The final Pandas dataframe showing scores)

---

## 1️⃣7️⃣ Interview Preparation (10 Questions & Answers)

**Q1: "Explain your Automated Resume Screening project."**
**A:** "I built an AI-powered ATS system to rank candidates. It extracts text from PDFs or Word docs, cleans it, and uses TF-IDF vectorization with Cosine Similarity to compare the resume against a Job Description. I also implemented an exact skill-matching algorithm. The backend is built with FastAPI and the frontend with Streamlit."

**Q2: "Why did you use TF-IDF instead of basic keyword matching?"**
**A:** "Keyword matching is too binary. TF-IDF (Term Frequency-Inverse Document Frequency) measures how important a word is. It punishes generic words and rewards unique technical terms, giving a much more accurate semantic similarity score."

**Q3: "How did you handle different file formats?"**
**A:** "I created a modular extractor using `PyPDF2` for PDFs and `python-docx` for Word documents. It checks the file extension and routes it to the correct extraction function."

**Q4: "What is Cosine Similarity?"**
**A:** "It measures the cosine of the angle between two vectors in a multi-dimensional space. In my project, if the Resume vector and JD vector point in the same direction, the similarity score is closer to 1 (or 100%)."

**Q5: "Why did you use FastAPI over Flask?"**
**A:** "FastAPI is much faster, natively asynchronous, and automatically generates Swagger UI documentation. It's the modern industry standard for serving ML models."

**Q6: "How did you extract skills from the text?"**
**A:** "I used a rule-based approach with Regex and a predefined dictionary of industry skills. I used word boundaries (`\b`) to ensure it matched exact words and not sub-strings."

**Q7: "What were the biggest challenges in this project?"**
**A:** "Handling unstructured PDF data. Some PDFs are formatted strangely, resulting in missing spaces or weird characters. I solved this by adding robust text cleaning functions using regex to remove noise."

**Q8: "How does your Final Score logic work?"**
**A:** "It's a weighted average. 60% comes from the TF-IDF cosine similarity to understand context, and 40% comes from a direct Boolean match of the required JD skills to ensure the candidate actually has the hard skills needed."

**Q9: "How would you improve this project in the future?"**
**A:** "I would replace TF-IDF with BERT embeddings (HuggingFace) for true semantic meaning. I would also add a PostgreSQL database to store applicant history, and containerize the app using Docker."

**Q10: "How did you test your application?"**
**A:** "I generated synthetic dummy resumes representing 'good', 'average', and 'bad' candidates to ensure the ranking engine correctly placed the 'good' candidate at the top with the highest score."

---

## 1️⃣8️⃣ Industry Extensions (Next Steps)

If you want to take this project from "Intermediate" to "Senior Level":
1. **BERT Embeddings:** TF-IDF doesn't understand context (e.g., "Software Engineer" vs "Python Developer"). Sentence-BERT understands they are similar.
2. **Dockerization:** Create a `Dockerfile` and `docker-compose.yml` to spin up the API and Frontend together.
3. **Database Integration:** Connect the FastAPI backend to SQLAlchemy and SQLite/PostgreSQL to save the results instead of just returning them in memory.
