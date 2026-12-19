


import os
import json
import time
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")

else:
    client = genai.Client(api_key=api_key)

    topic = input("Enter your topic: ")

    prompt = f"""
    Create exactly 5 simple MCQ questions about {topic}.

    Return only valid JSON in this format:
    {{
      "questions": [
        {{
          "question": "Question text",
          "options": {{
            "A": "Option one",
            "B": "Option two",
            "C": "Option three",
            "D": "Option four"
          }},
          "answer": "A",
          "explanation": "Simple explanation of why the answer is correct"
        }}
      ]
    }}

    The answer must be A, B, C, or D.
    Give a simple explanation for every question.
    Do not include markdown.
    """

    # Gemini API with retry handling
    response = None

    for attempt in range(3):
        try:
            print("\nConnecting to Gemini AI...")

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            print("Quiz generated successfully!")
            break

        except Exception as e:
            print(f"Gemini server busy. Attempt {attempt + 1}/3")

            if attempt < 2:
                print("Retrying after 10 seconds...")
                time.sleep(10)
            else:
                print("Unable to generate quiz. Please try again later.")
                exit()

    try:
        quiz = json.loads(response.text)

        score = 0
        total_questions = len(quiz["questions"])

        print("\n--- CONCEPTVERSE AI QUIZ ---\n")

        for i, q in enumerate(quiz["questions"], 1):

            print(f"\nQuestion {i}: {q['question']}")

            for option, value in q["options"].items():
                print(f"{option}) {value}")

            user_answer = input(
                "Your answer (A/B/C/D): "
            ).strip().upper()

            while user_answer not in ["A", "B", "C", "D"]:
                print("Invalid input! Please enter A, B, C or D.")
                user_answer = input(
                    "Your answer (A/B/C/D): "
                ).strip().upper()

            if user_answer == q["answer"].upper():
                print("Correct answer!")
                print("Excellent! You understood the concept correctly.")
                score += 1

            else:
                print("Wrong answer!")
                print("Correct answer:", q["answer"])
                print("Explanation:", q["explanation"])

        print("\n--- QUIZ RESULT ---")
        print("Your Score:", score, "/", total_questions)
        print("Percentage:", round((score / total_questions) * 100, 2), "%")

        print("\nThank you for attending ConceptVerse AI Quiz!")

    except (json.JSONDecodeError, KeyError, TypeError) as e:
        print("Quiz response format error. Please try again.")
        print("Error:", e)
