def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A)London", "B)Berlin", "C)Paris", "D)Madrid"],
            "answer": "C)Paris"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["A)Earth", "B)Jupiter", "C)Saturn", "D)Mars"],
            "answer": "B)Jupiter"
        },
        {
            "question": "Who wrote 'To Kill a Mockingbird'?",
            "options": ["A)Harper Lee", "B)Mark Twain", "C)Ernest Hemingway", "D)F. Scott Fitzgerald"],
            "answer": "A)Harper Lee"
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["A)H2O", "B)CO2", "C)O2", "D)NaCl"],
            "answer": "A)H2O"
        },
        {
            "question": "Who painted the Mona Lisa?",
            "options": ["A)Vincent van Gogh", "B)Pablo Picasso", "C)Leonardo da Vinci", "D)Claude Monet"],
            "answer": "C)Leonardo da Vinci"
        },
    ]
    score = 0

    for index, q in enumerate(questions):
        print(f"Q{index + 1}: {q['question']}")
        for option in q["options"]:
            print(option)

        user_answer = input("Your answer (A/B/C/D): ")
        # Check if the first character of the answer matches
        if user_answer.strip().upper() == q["answer"][0]:
            print("Correct!")
            score += 1

    print(f"Your final score is: {score}/{len(questions)}")


run_quiz()
