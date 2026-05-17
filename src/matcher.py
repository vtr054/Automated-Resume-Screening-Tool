from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(resume_text, job_description_text):
    """
    Calculates the cosine similarity between a resume and a job description
    using TF-IDF vectorization.
    
    Returns a score between 0 and 100.
    """
    if not resume_text or not job_description_text:
        return 0.0

    # Create a list of texts
    documents = [job_description_text, resume_text]
    
    # Initialize TF-IDF Vectorizer
    # stop_words='english' removes common words like 'the', 'is', 'in'
    vectorizer = TfidfVectorizer(stop_words='english')
    
    try:
        # Fit and transform the documents
        tfidf_matrix = vectorizer.fit_transform(documents)
        
        # Calculate Cosine Similarity
        # tfidf_matrix[0] is JD, tfidf_matrix[1] is Resume
        match_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        
        # Convert to percentage
        return round(match_score * 100, 2)
        
    except Exception as e:
        print(f"Error calculating similarity: {e}")
        return 0.0
