import streamlit as st
import pandas as pd
import requests
import os

# Configuration
API_URL = "http://127.0.0.AI:8000/api/rank" # Assuming FastAPI runs on 8000 locally
# Wait, let's use standard localhost
API_URL = "http://127.0.0.1:8000/api/rank"

st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

st.title("📄 Automated Resume Screening Tool")
st.markdown("Upload resumes and a Job Description to let AI find the best candidates.")

# Layout
col1, col2 = st.columns([1, 2])

with col1:
    st.header("1. Job Description")
    job_description = st.text_area("Paste the Job Description here", height=250)
    
    st.header("2. Resumes")
    uploaded_files = st.file_uploader("Upload Resumes (PDF, DOCX, TXT)", type=["pdf", "docx", "txt"], accept_multiple_files=True)
    
    process_btn = st.button("Rank Candidates", type="primary", use_container_width=True)

with col2:
    st.header("Results & Rankings")
    
    if process_btn:
        if not job_description:
            st.error("Please enter a Job Description.")
        elif not uploaded_files:
            st.error("Please upload at least one resume.")
        else:
            with st.spinner("Processing Resumes and Extracting Skills..."):
                try:
                    # Prepare files for API request
                    files = []
                    for file in uploaded_files:
                        files.append(("files", (file.name, file.getvalue(), file.type)))
                    
                    data = {"job_description": job_description}
                    
                    # Call FastAPI backend
                    response = requests.post(API_URL, data=data, files=files)
                    
                    if response.status_code == 200:
                        result_data = response.json()
                        jd_skills = result_data.get("job_description_skills", [])
                        rankings = result_data.get("results", [])
                        
                        st.success("Analysis Complete!")
                        st.info(f"**Skills found in JD:** {', '.join(jd_skills) if jd_skills else 'None detected'}")
                        
                        if rankings:
                            # Display as a DataFrame
                            df = pd.DataFrame(rankings)
                            # Reorder and format columns
                            df = df[['filename', 'final_score', 'similarity_score', 'skill_match_score', 'extracted_skills', 'missing_skills']]
                            df.columns = ['Candidate (File)', 'Final Score (%)', 'TF-IDF Similarity (%)', 'Skill Match (%)', 'Skills Found', 'Missing Skills']
                            
                            # Format list columns for better display
                            df['Skills Found'] = df['Skills Found'].apply(lambda x: ", ".join(x))
                            df['Missing Skills'] = df['Missing Skills'].apply(lambda x: ", ".join(x))
                            
                            st.dataframe(df, use_container_width=True, hide_index=True)
                            
                            st.markdown("### Top Candidate Analysis")
                            top_candidate = rankings[0]
                            st.write(f"🏆 **{top_candidate['filename']}** is the best match with a score of **{top_candidate['final_score']}%**.")
                            st.write(f"- **Matching Skills:** {', '.join(top_candidate['extracted_skills']) or 'None'}")
                            st.write(f"- **Missing Skills:** {', '.join(top_candidate['missing_skills']) or 'None'}")
                            
                            # Option to download results
                            csv = df.to_csv(index=False).encode('utf-8')
                            st.download_button(
                                label="Download Report as CSV",
                                data=csv,
                                file_name='resume_screening_report.csv',
                                mime='text/csv',
                            )
                        else:
                            st.warning("No valid resumes could be processed.")
                            
                except Exception as e:
                    st.error(f"Error connecting to backend: {e}")
                    st.info("Make sure the FastAPI backend is running! (`uvicorn api.main:app --reload`)")
    else:
        st.info("Upload files and click 'Rank Candidates' to see results.")
