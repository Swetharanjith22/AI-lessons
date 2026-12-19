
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

    # Function to generate simple explanation
    def generate_simple_explanation(question, correct_answer, original_explanation):

        prompt = f"""
        A student has answered a quiz question incorrectly.

        Question: {question}
        Correct Answer: {correct_answer}
        Original Explanation: {original_explanation}

        Explain the correct answer in very simple English.
        Use easy words and a simple real-world example if useful.
        Keep the explanation short and student-friendly.
        Do not give another quiz question.
        """

        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

                return response.text.strip()

            except Exception:
                print(
                    f"Explanation generation failed. "
                    f"Attempt {attempt + 1}/3"
                )

                if attempt < 2:
                    time.sleep(5)

        return "Please review the correct answer and try again."

    # Get topic
    topic = input("Enter your topic: ")

    # Quiz generation prompt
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

        except Exception:
            print(f"Gemini server busy. Attempt {attempt + 1}/3")

            if attempt < 2:
                print("Retrying after 10 seconds...")
                time.sleep(10)
            else:
                print("Unable to generate quiz. Please try again later.")
                exit()

    # Read and evaluate quiz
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

            correct_option = q["answer"].upper()
            correct_text = q["options"][correct_option]

            if user_answer == correct_option:

                print("\nCorrect answer!")
                print("Excellent! You understood the concept correctly.")
                score += 1

            else:

                print("\nWrong answer!")

                print(
                    "Your answer:",
                    q["options"][user_answer]
                )

                print("Correct answer:", correct_text)

                print("\nGenerating a simpler explanation...")

                simple_explanation = generate_simple_explanation(
                    q["question"],
                    correct_text,
                    q["explanation"]
                )

                print("\n--- SIMPLE EXPLANATION ---")
                print(simple_explanation)

        # Final result
        print("\n--- QUIZ RESULT ---")

        print("Your Score:", score, "/", total_questions)

        print(
            "Percentage:",
            round((score / total_questions) * 100, 2),
            "%"
        )

        print("\nThank you for attending ConceptVerse AI Quiz!")

    except (json.JSONDecodeError, KeyError, TypeError) as e:

        print("Quiz response format error. Please try again.")
        print("Error:", e)
