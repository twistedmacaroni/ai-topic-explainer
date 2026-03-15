import sys
from google import genai
from google.genai import errors

def setup(api_key):
    global client
    client = genai.Client(api_key=api_key)

def get_slides(topic):
    prompt = f"""You are a tutor explaining "{topic}" to a school student.
Break the explanation into exactly 5 slides.
Use this format for each:

Slide 1: [title]
[explanation in 2-3 simple sentences]

Slide 2: [title]
[explanation in 2-3 simple sentences]

Keep going till Slide 5. No extra text before or after."""

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )
        return response.text
    except errors.ClientError as e:
        if "429" in str(e):
            return "Error: Quota exceeded. Please wait a minute and try again."
        return f"Error connecting to AI: {e}"

def answer_doubt(topic, context, doubt):
    prompt = f"""A student is learning about "{topic}". Here's what was explained so far:
{context}
Their doubt: "{doubt}"
Answer it simply and stay on topic. Don't repeat the whole explanation."""

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )
        return response.text
    except errors.ClientError as e:
        if "429" in str(e):
            return "Error: Quota exceeded. Please wait a minute and try again."
        return f"Error connecting to AI: {e}"