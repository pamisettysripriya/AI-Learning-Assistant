from models.ai_model import generate_text
from utils.prompts import quiz_prompt


def parse_quiz(text):

    questions = []

    parts = text.split("Question:")

    for part in parts:

        part = part.strip()

        if not part:
            continue

        lines = part.split("\n")

        question = lines[0].strip()

        options = []
        answer = ""

        for line in lines:

            line = line.strip()

            if line.startswith("A)") or line.startswith("B)") or line.startswith("C)") or line.startswith("D)"):
                options.append(line)

            if line.lower().startswith("answer"):
                answer = line.split(":")[-1].strip()

        if question and len(options) == 4 and answer:

            questions.append({
                "question": question,
                "options": options,
                "answer": answer
            })

    return questions


def generate_quiz(topic):

    prompt = quiz_prompt(topic)

    text = generate_text(prompt)

    quiz = parse_quiz(text)

    # fallback if parsing fails
    if len(quiz) == 0:

        quiz = [
            {
                "question": f"What is {topic}?",
                "options": [
                    "A) A concept in computing",
                    "B) A programming language",
                    "C) A database",
                    "D) A hardware device"
                ],
                "answer": "A"
            }
        ]

    return quiz