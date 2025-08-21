import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found! Please set it in the .env file.")

# Configure Gemini with your API key
genai.configure(api_key=api_key)

def generate_quiz(subject: str, num_questions: int = 5):
    """
    Generates quiz questions and answers for a given subject using Gemini.
    """
    prompt = (
        f"Generate {num_questions} multiple-choice quiz questions on the topic '{subject}'. "
        f"For each question, provide 4 options and the correct answer at the end."
    )

    # ✅ Use the latest stable model
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(prompt)

    return response.text if response and response.text else "No response from Gemini."

if __name__ == "__main__":
    subject = input("Enter a subject (e.g., Physics, Geography, India): ")
    quiz = generate_quiz(subject, num_questions=5)
    print("\nGenerated Quiz:\n")
    print(quiz)
