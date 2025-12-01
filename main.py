from scraper import scrape_job_description
from resume_parser import read_resume_text
from llm_client import generate_suggestions
import os

def main():
    # Hardcoded for testing
    # Using a real job URL might be flaky if it changes, but let's try a stable one or just a random one.
    # For now, I'll use a placeholder or a very generic one.
    # Actually, let's use a dummy URL that we know won't work to test error handling, 
    # OR better, just use a real one. Let's try a google careers one or similar if possible, 
    # but for now let's just use a sample URL.
    job_url = "https://www.python.org/jobs/" 
    # This is a listing page, not a JD, but it should scrape text fine for testing.
    
    resume_path = "resume.txt"
    
    print("--- Testing Job Application Assistant Core Logic ---")
    
    print(f"\n1. Scraping job description from: {job_url}")
    jd = scrape_job_description(job_url)
    print(f"   Result (first 200 chars):\n   {jd[:200]}...")
    
    print(f"\n2. Reading resume from: {resume_path}")
    resume = read_resume_text(resume_path)
    print(f"   Result (first 200 chars):\n   {resume[:200]}...")
    
    print("\n3. Generating suggestions (Mocking if no API key)...")
    if not os.getenv("OPENAI_API_KEY"):
        print("   [NOTICE] No OPENAI_API_KEY found. Skipping actual API call to save credits/avoid error.")
        print("   (Logic is implemented, just need the key in .env)")
    else:
        suggestions = generate_suggestions(jd, resume)
        print("\n--- Suggestions ---")
        print(suggestions)

if __name__ == "__main__":
    main()
