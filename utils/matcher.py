from sentence_transformers import SentenceTransformer, util
import torch

# Load model once (cache ho jata hai)
model = SentenceTransformer('all-MiniLM-L6-v2')

def compute_match(resume_text: str, job_desc: str) -> dict:
    """
    Returns match percentage, matched keywords, and a recommendation.
    """
    # Encode both texts
    embeddings = model.encode([resume_text, job_desc], convert_to_tensor=True)
    # Compute cosine similarity
    cosine_score = util.pytorch_cos_sim(embeddings[0], embeddings[1]).item()
    match_percent = round(cosine_score * 100, 1)

    # Simple recommendations based on score
    if match_percent >= 70:
        recommendation = "Strong Match! Your resume aligns well with the job description."
    elif match_percent >= 50:
        recommendation = "Moderate Match. Consider tailoring your resume with more relevant keywords from the job description."
    else:
        recommendation = "Low Match. Review the job requirements and update your resume with missing skills/experience."

    # Extract top keywords? We can show overlapping words later; for now keep it simple.
    return {
        "match_percent": match_percent,
        "recommendation": recommendation
    }