# 📄 Automated Resume Screening Tool

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

## 📌 Overview
The **Automated Resume Screening Tool** is an AI-powered pipeline designed to streamline the HR recruitment process. It reads multiple resumes (PDF, DOCX, TXT), cleans the text, extracts technical skills, and matches them against a provided Job Description (JD) using Natural Language Processing (NLP) techniques like TF-IDF and Cosine Similarity. 

## 🚨 The Problem
HR professionals receive hundreds of resumes for a single job posting. Manually screening these resumes is:
- **Time-Consuming:** It takes hours to read and filter candidates.
- **Prone to Bias:** Human fatigue can lead to missing good candidates.
- **Inefficient:** Simple keyword matching isn't enough to understand candidate suitability.

## 💡 The Solution
This tool automates the process by:
1. Extracting text automatically from different file formats.
2. Applying TF-IDF Vectorization to understand the semantic importance of words in the resume compared to the JD.
3. Calculating a **Final Match Score** based on Cosine Similarity (60% weight) and Exact Skill Matching (40% weight).
4. Generating a ranked dashboard to instantly see the best candidates.

## 🚀 Features
- **Multi-Format Support:** Reads `.pdf`, `.docx`, and `.txt` files.
- **Skill Extraction:** Uses rule-based dictionaries to extract industry-standard tech skills.
- **Advanced Scoring Logic:** Uses `scikit-learn` for TF-IDF Cosine Similarity.
- **Missing Skills Detection:** Tells you exactly what the candidate lacks.
- **FastAPI Backend:** Modular, industry-standard REST API for processing.
- **Streamlit Dashboard:** Beautiful, interactive UI for HR personnel.

## 🏗️ Architecture

```text
[ Resumes (PDF/DOCX) ] ----> [ Text Extractor (PyPDF2/docx) ]
                                      |
[ Job Description ] -------> [ Text Cleaner (Regex/NLTK) ]
                                      |
                             [ Skill Extractor (DB/spaCy) ]
                                      |
                        [ TF-IDF Vectorizer & Cosine Sim ]
                                      |
                           [ Scoring & Ranking Engine ]
                                      |
                              [ FastAPI Backend ]
                                      |
                            [ Streamlit Dashboard ] ---> [ Output CSV / Ranked UI ]
```

## 🛠️ Tech Stack
- **Core Language:** Python 3.10+
- **Machine Learning & NLP:** `scikit-learn`, `spaCy`
- **Text Extraction:** `PyPDF2`, `python-docx`
- **Backend/API:** `FastAPI`, `uvicorn`
- **Frontend/UI:** `Streamlit`, `pandas`

## ⚙️ How to Run Locally

### 1. Setup Virtual Environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the FastAPI Backend
Open a terminal and run:
```bash
uvicorn api.main:app --reload
```
The API will be available at `http://127.0.0.1:8000`. You can view the swagger docs at `http://127.0.0.1:8000/docs`.

### 4. Run the Streamlit Frontend
Open a **new** terminal and run:
```bash
streamlit run frontend/app.py
```
The dashboard will open in your browser at `http://localhost:8501`.

## 📸 Screenshots
*(Add screenshots of your working project here before uploading to your portfolio)*
- `dashboard.png` - The main Streamlit interface.
- `results.png` - The ranking table showing Candidate Scores and Missing Skills.

## 🎓 Learning Outcomes
- Built a complete end-to-end Machine Learning web application.
- Implemented NLP techniques (TF-IDF, Cosine Similarity) from scratch.
- Learned to architect decoupled systems using FastAPI and Streamlit.
- Gained experience handling unstructured data (PDFs/Word docs).

---
*Built as a portfolio project for AI/ML and Data Science roles.*
