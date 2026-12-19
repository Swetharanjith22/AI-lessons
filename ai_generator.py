
import os
import json
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def generate_learning_content(education_level, subject, topic, interest):

    prompt = f"""
    You are an expert personalized learning assistant.

    Student Details:
    Education Level: {education_level}
    Subject: {subject}
    Topic: {topic}
    Interest: {interest}

    Generate five sections:
    1. Interest-based story
    2. Academic explanation
    3. Real-life example
    4. Exactly 5 important key points
    5. Learning takeaway

    Instructions:
    - Use simple language suitable for the student's education level.
    - Connect the student's interest naturally with the topic.
    - Maintain factual and scientific accuracy.
    - Explain difficult terms simply.
    - Avoid unnecessary repetition.
    - Generate exactly 5 key points.

    Return ONLY valid JSON without Markdown code fences.

    Use this structure:
    {{
        "story": "Interest-based story",
        "explanation": "Academic explanation",
        "real_life_example": "Practical example",
        "key_points": [
            "Point 1",
            "Point 2",
            "Point 3",
            "Point 4",
            "Point 5"
        ],
        "learning_takeaway": "Learning takeaway"
    }}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={"http_options": {"timeout": 30000}}
        )

        result = json.loads(response.text)

        # Validate AI response
        required_fields = [
            "story",
            "explanation",
            "real_life_example",
            "key_points",
            "learning_takeaway"
        ]

        if not isinstance(result, dict):
            print("Error: AI response is not a JSON object.")
            return None

        # Check all five sections
        if not all(field in result for field in required_fields):
            print("Error: AI response is missing required sections.")
            return None

        # Check exactly five key points
        if not isinstance(result["key_points"], list) or len(result["key_points"]) != 5:
            print("Error: AI must generate exactly 5 key points.")
            return None

        return result

    except json.JSONDecodeError:
        print("Error: AI returned invalid JSON.")
        return None

    except Exception as error:
        print(f"AI generation error: {error}")
        return None


# Test the function
if __name__ == "__main__":

    print("ConceptVerse AI - Member 3")

    education_level = input("\nEnter Education Level: ").strip()
    subject = input("Enter Subject: ").strip()
    topic = input("Enter Topic: ").strip()
    interest = input("Enter Your Interest: ").strip()

    if not all([education_level, subject, topic, interest]):
        print("Please enter all four details.")

    else:
        print("\nGenerating learning content...")

        result = generate_learning_content(
            education_level, subject, topic, interest
        )

        if result:
            print("\n========== CONCEPTVERSE AI OUTPUT ==========")

            print("\n1. INTEREST-BASED STORY")
            print(result["story"])

            print("\n2. ACADEMIC EXPLANATION")
            print(result["explanation"])

            print("\n3. REAL-LIFE EXAMPLE")
            print(result["real_life_example"])

            print("\n4. IMPORTANT KEY POINTS")
            for point in result["key_points"]:
                print("-", point)

            print("\n5. LEARNING TAKEAWAY")
            print(result["learning_takeaway"])

            print("\n============================================")

