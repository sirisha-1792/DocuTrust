import google.generativeai as genai
from dotenv import load_dotenv
import os


load_dotenv()


genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)



model = genai.GenerativeModel(
    "gemini-2.5-flash"
)



def generate_answer(question, context):

    prompt = f"""
You are a document assistant.

Answer only from the context below.

Context:
{context}


Question:
{question}


If the answer is not available, say:
"Not found in document".
"""


    response = model.generate_content(prompt)


    if response.candidates:

        return response.candidates[0].content.parts[0].text


    return "No answer generated"