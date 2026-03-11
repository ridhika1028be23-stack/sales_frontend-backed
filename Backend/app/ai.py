import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def generate_summary(data_text):

    prompt = f"""
    Analyze the following sales dataset and generate a professional business summary.

    Include:
    - Total revenue insights
    - Top selling categories
    - Regional performance
    - Important trends
    - Executive summary

    Dataset:
    {data_text}
    """

    response = model.generate_content(prompt)

    return response.text