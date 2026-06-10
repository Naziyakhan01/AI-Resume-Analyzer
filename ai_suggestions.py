import google.generativeai as genai
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("Loaded Key:", api_key)

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

def get_ai_feedback(resume_text, job_description):

    try:
        prompt = f"""
        Analyze this resume against the job description.

        Resume:
        {resume_text}

        Job Description:
        {job_description}

        Give ATS improvement suggestions and missing skills.
        """

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:
        return f"AI Error: {str(e)}"