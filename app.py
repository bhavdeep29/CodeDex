from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Quiz questions
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Paris", "London", "Berlin", "Rome"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Mars", "Venus", "Jupiter"],
        "answer": "Mars"
    },
    {
        "question": "What is the largest mammal?",
        "options": ["Elephant", "Blue Whale", "Giraffe", "Hippo"],
        "answer": "Blue Whale"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["Charles Dickens", "William Shakespeare", "Mark Twain", "Jane Austen"],
        "answer": "William Shakespeare"
    },
    {
        "question": "Which programming language is known for its snake logo?",
        "options": ["Java", "Python", "C++", "Ruby"],
        "answer": "Python"
    }
]

@app.route("/", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        score = 0
        for i, q in enumerate(questions):
            user_answer = request.form.get(f"q{i}")
            if user_answer == q["answer"]:
                score += 1
        return f"<h1>Quiz Over!</h1><p>Your score: {score} / {len(questions)}</p>"
    
    random.shuffle(questions)  # Shuffle questions
    return render_template("quiz.html", questions=questions)

if __name__ == "__main__":
    app.run(debug=True)
