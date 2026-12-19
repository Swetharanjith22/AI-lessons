from ai_generator import generate_learning_content

print("=== ConceptVerse AI - Final Module Test ===")

education_level = input("Education Level: ").strip()
subject = input("Subject: ").strip()
topic = input("Topic: ").strip()
interest = input("Interest: ").strip()

if not all([education_level, subject, topic, interest]):
    print("Please enter all four details.")

else:
    result = generate_learning_content(
        education_level,
        subject,
        topic,
        interest
    )

    if result:
        print("\nModule Integration Test Successful!")
        print("\nGenerated Content:")

        for section, content in result.items():
            print(f"\n{section.upper()}")

            if isinstance(content, list):
                for point in content:
                    print("-", point)
            else:
                print(content)

    else:
        print("\nModule Integration Test Failed!")