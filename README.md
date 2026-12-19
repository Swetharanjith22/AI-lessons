# ConceptVerse AI – Member 3
## AI Story & Explanation Generation Module

### 1. Module Overview
This module generates personalized learning content using Google's Gemini AI API.

It connects the student's interest with the selected academic topic to make learning easier and more engaging.

### 2. Student Inputs

The module accepts four inputs:

1. Education Level
2. Subject
3. Topic
4. Interest

### 3. Generated Outputs

Based on the student inputs, the AI generates five sections:

1. **Interest-Based Story** – A story connecting the student's interest with the academic topic.
2. **Academic Explanation** – A simple explanation of the selected topic.
3. **Real-Life Example** – A practical example related to the topic.
4. **Important Key Points** – Exactly five important points.
5. **Learning Takeaway** – A summary of what the student learns.

### 4. Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv
- JSON

### 5. Project Files

- `ai_generator.py` – Main AI content generation logic.
- `test_module.py` – Tests the module independently.
- `requirements.txt` – Lists required Python packages.
- `.env` – Stores the Gemini API key.
- `.gitignore` – Prevents sensitive files and virtual environment from being uploaded.
- `README.md` – Project documentation.

### 6. Installation

Install the required packages using:

```bash
pip install -r requirements.txt
```

### 7. API Configuration

Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key
```

Keep the API key private. Never upload the `.env` file to GitHub.

### 8. Running the Module

Run the main program:

```bash
python ai_generator.py
```

Enter the four student details when prompted.

### 9. Testing the Module

Run:

```bash
python test_module.py
```

The test checks whether the module can generate all five learning sections using the supplied student details.

### 10. Module Integration

The main reusable function is:

```python
generate_learning_content(
    education_level,
    subject,
    topic,
    interest
)
```

It returns the generated content as a Python dictionary containing five sections.

The module can be imported into another Python file:

```python
from ai_generator import generate_learning_content
```

### 11. Validation and Error Handling

- Checks whether all required output sections are present.
- Ensures that exactly five key points are generated.
- Handles invalid JSON responses.
- Handles API and other generation errors.

### 12. Current Status

- Gemini API connection successful.
- Dynamic input collection completed.
- Five-section content generation completed.
- JSON response validation completed.
- Independent module testing successful.
- Requirements file prepared.

**Module:** Member 3 – AI Story & Explanation Generation  
**Project:** ConceptVerse AI