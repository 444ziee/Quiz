def run_quiz():
    questions = [
        {
            "question": "What is the capital of India?",
            "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
            "answer": "B"
        },
        {
            "question": "Which language is this project written in?",
            "options": ["A. Java", "B. C++", "C. Python", "D. HTML"],
            "answer": "C"
        },
        {
            "question": "What does CPU stand for?",
            "options": [
                "A. Central Processing Unit",
                "B. Computer Personal Unit",
                "C. Central Program Utility",
                "D. Computer Processing User"
            ],
            "answer": "A"
        },
        {
            "question": "Which of these is used to store data permanently?",
            "options": ["A. RAM", "B. Cache", "C. Hard Drive", "D. Register"],
            "answer": "C"
        },
        {
            "question": "What does AI stand for?",
            "options": [
                "A. Automated Internet",
                "B. Artificial Intelligence",
                "C. Advanced Information",
                "D. Applied Innovation"
            ],
            "answer": "B"
        }
    ]

    score = 0

    print("\n🧠 QUIZ GAME")
    print("=" * 35)

    for number, question in enumerate(questions, start=1):
        print(f"\nQuestion {number}: {question['question']}")

        for option in question["options"]:
            print(option)

        while True:
            try:
                answer = input("Your answer (A/B/C/D): ").upper()

                if answer not in ["A", "B", "C", "D"]:
                    raise ValueError

                break

            except ValueError:
                print("❌ Please enter only A, B, C, or D.")

        if answer == question["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was {question['answer']}.")

    percentage = (score / len(questions)) * 100

    print("\n" + "=" * 35)
    print("🏆 QUIZ COMPLETE!")
    print(f"Score: {score}/{len(questions)}")
    print(f"Percentage: {percentage:.1f}%")

    if percentage == 100:
        print("🌟 Perfect score!")
    elif percentage >= 60:
        print("👏 Good job!")
    else:
        print("📚 Keep practicing!")


def main():
    while True:
        run_quiz()

        again = input("\nDo you want to play again? (yes/no): ").lower()

        if again != "yes":
            print("\n👋 Thanks for playing!")
            break


if __name__ == "__main__":
    main()