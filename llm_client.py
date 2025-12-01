import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_suggestions(job_description, resume_text):
    """
    Generates resume suggestions using OpenAI.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Error: OPENAI_API_KEY not found in environment variables. Please create a .env file with your key."
    
    client = OpenAI(api_key=api_key)
    
    prompt = f"""
    You are an expert career coach and resume writer.
    
    Here is a Job Description:
    {job_description}
    
    Here is a Candidate's Resume:
    {resume_text}
    
    Please analyze the resume against the job description and provide the following sections in Markdown:

    ### Improved Summary
    Rewrite the professional summary to better align with the JD, focusing on relevant keywords and achievements.

    ### Experience Bullet Points
    Suggest specific improvements for 3-5 key bullet points. Show the "Before" (implied) and "After" versions, highlighting impact and metrics.

    ### Tailored Resume Version
    Provide a brief overview of how the resume should be structured or tailored for this specific role. Mention any missing skills or sections that should be added.
    
    Ensure the output is clean, professional, and directly usable by the candidate.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful career assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error calling OpenAI: {e}"
