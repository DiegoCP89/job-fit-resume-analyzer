from app.services.phrases import replace_phrases
from app.services.stop_words import remove_stop_words
from app.services.synonyms import replace_synonyms


def analyze_resume(resume_text, job_description, repository):
    """
    Compare a resume with a job description using keyword matching.

    Both texts are expected to be already normalized.

    Args:
        resume_text: Text extracted from the resume.
        job_description: Text of the job description.
        repository: Provides the canonical form of each word (synonyms).

    Returns:
        tuple:
            matched_words: Job keywords found in the resume.
            missing_words: Job keywords not found in the resume.
            match_score: Percentage of job keywords found in the resume.
    """
    resume_text = replace_phrases(resume_text)
    job_description = replace_phrases(job_description)

    resume_words = set(resume_text.split())
    job_words = set(job_description.split())

    resume_words = replace_synonyms(resume_words, repository)
    job_words = replace_synonyms(job_words, repository)

    resume_words = remove_stop_words(resume_words)
    job_words = remove_stop_words(job_words)

    matched_words = job_words.intersection(resume_words)
    missing_words = job_words.difference(resume_words)

    match_score = len(matched_words) / len(job_words) * 100

    return matched_words, missing_words, match_score
