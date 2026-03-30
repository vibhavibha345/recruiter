def calculate_match_score(resume_keywords, job_keywords):
    match = set(resume_keywords) & set(job_keywords)
    score = len(match) / len(job_keywords) * 100 if job_keywords else 0
    return round(score, 2), list(match)