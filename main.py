
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash"

system_message = """
You are a helpful AI tutor.
Explain concepts in simple language with examples.
"""

user_prompt = "Explain how machine learning works in simple words."

temperatures = [0, 1]

with open("output.txt", "w", encoding="utf-8") as file:

    for temperature in temperatures:

        response = client.models.generate_content(
            model=MODEL,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_message,
                temperature=temperature
            )
        )

        answer = response.text
        usage = response.usage_metadata

        input_tokens = usage.prompt_token_count
        output_tokens = usage.candidates_token_count
        total_tokens = usage.total_token_count

        result = f"""
====================================
Temperature: {temperature}
Model: {MODEL}

Response:
{answer}

Token Usage:
Input tokens: {input_tokens}
Output tokens: {output_tokens}
Total tokens: {total_tokens}
====================================
"""

        print(result)
        file.write(result)

print("Results saved in output.txt")
