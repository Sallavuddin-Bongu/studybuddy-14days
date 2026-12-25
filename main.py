from studybuddy.chains import make_flashcards, make_quiz


topic = "Neural Networks"


# FLASHCARDS

print("\n========== FIVE FLASHCARDS ==========\n")

flashcard_set = make_flashcards(topic)

for i, card in enumerate(flashcard_set.flashcards, 1):
    print(f"{i}. {card.question}")
    print("Answer:", card.answer)
    print()


# QUIZ

print("\n========== THREE QUESTIONS QUIZ ==========\n")

quiz = make_quiz(topic)

score = 0

for i, question in enumerate(quiz.questions, 1):

    print(f"\n{i}. {question.question}")

    for j, option in enumerate(question.options):
        print(f"{j}. {option}")

    while True:
        try:
            answer = int(input("Enter your answer (0-3): "))

            if 0 <= answer <= 3:
                break

            print("Enter a number between 0 and 3.")

        except ValueError:
            print("Please enter a valid number.")

    if answer == question.correct_index:
        print("Correct!")
        score += 1

    else:
        print("Wrong!")
        print(
            "Correct answer:",
            question.options[question.correct_index]
        )


# RESULT

print("\n========== QUIZ RESULT ==========")

print(f"Your score: {score}/{len(quiz.questions)}")