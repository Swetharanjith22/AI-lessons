# ConceptVerse AI – Member 3 Integration Contract

## 1. Module Name
AI Story & Explanation Generation

## 2. Purpose
This module generates personalized learning content based on student details using the Google Gemini API.

## 3. Input Requirements

The backend should provide these four values:

| Field | Description | Example |
|---|---|---|
| education_level | Student's education level | College |
| subject | Selected subject | Data Analytics |
| topic | Learning topic | Excel Sorting and Filtering |
| interest | Student's interest | Volleyball |

## 4. Expected Function

```python
generate_learning_content(
    education_level,
    subject,
    topic,
    interest
)
```

## 5. Expected Output

The function returns a Python dictionary with five sections:

```json
{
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
}
```

## 6. Integration Example

```python
from ai_generator import generate_learning_content

result = generate_learning_content(
    "College",
    "Data Analytics",
    "Excel Sorting and Filtering",
    "Volleyball"
)

if result:
    print(result)
else:
    print("Content generation failed.")
```

## 7. Error Handling

The function returns `None` if:
- Gemini returns invalid JSON.
- Required output sections are missing.
- Key points are not exactly five.
- An API or other generation error occurs.

## 8. Environment Requirements

Required packages:
- google-genai
- python-dotenv

Install using:

```bash
pip install -r requirements.txt
```

The Gemini API key must be configured in the `.env` file.

## 9. Backend Integration Notes

- The backend must collect all four student inputs.
- It should call `generate_learning_content()` with those inputs.
- It should handle a `None` result as a generation failure.
- It can convert the returned dictionary into a JSON HTTP response.
- The backend framework can be Flask or FastAPI.

**Module Owner:** Member 3  
**Project:** ConceptVerse AI