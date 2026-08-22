from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "quiz_secret_key_123"  # needed to use session

# quiz questions stored as a list of dictionaries
quiz_data = [
    {
        "question": "Which language runs in a web browser?",
        "options": ["Java", "C", "Python", "JavaScript"],
        "answer": "JavaScript"
    },
    {
        "question": "What does CSS stand for?",
        "options": [
            "Central Style Sheets",
            "Cascading Style Sheets",
            "Cascading Simple Sheets",
            "Cars SUVs Sailboats"
        ],
        "answer": "Cascading Style Sheets"
    },
    {
        "question": "What does HTML stand for?",
        "options": [
            "Hypertext Markup Language",
            "Hypertext Machine Language",
            "Hyperlinks and Text Markup Language",
            "Home Tool Markup Language"
        ],
        "answer": "Hypertext Markup Language"
    },
    {
        "question": "Which of these is not a Python web framework?",
        "options": ["Flask", "Django", "React", "FastAPI"],
        "answer": "React"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "<!-- -->", "#", "/* */"],
        "answer": "#"
    }
]


def get_progress_class(qnum, total):
    """
    Calculates how far along the quiz the user is, rounded to
    the nearest 10%, and returns a CSS class name like 'p40'.
    Doing the math here in Python (instead of inside the HTML
    template) keeps the template clean and avoids putting any
    calculation inside an inline style attribute.
    """
    percent = round((qnum / total) * 100 / 10) * 10  # round to nearest 10
    return f"p{percent}"


@app.route("/")
def home():
    # reset the quiz every time the user starts fresh
    session["current"] = 0
    session["score"] = 0
    return redirect(url_for("question"))


@app.route("/question", methods=["GET"])
def question():
    current = session.get("current", 0)

    # if all questions are done, show the result page
    if current >= len(quiz_data):
        return redirect(url_for("result"))

    q = quiz_data[current]
    qnum = current + 1
    total = len(quiz_data)

    return render_template(
        "index.html",
        question=q["question"],
        options=q["options"],
        qnum=qnum,
        total=total,
        progress_class=get_progress_class(qnum, total),
        feedback=None
    )


@app.route("/check", methods=["POST"])
def check():
    current = session.get("current", 0)
    selected = request.form.get("option")
    correct_answer = quiz_data[current]["answer"]

    if selected == correct_answer:
        session["score"] = session.get("score", 0) + 1
        feedback = "correct"
        message = "Correct Answer! 🎉"
    else:
        feedback = "wrong"
        message = f'Incorrect! The correct answer is "{correct_answer}".'

    q = quiz_data[current]
    qnum = current + 1
    total = len(quiz_data)

    return render_template(
        "index.html",
        question=q["question"],
        options=q["options"],
        qnum=qnum,
        total=total,
        progress_class=get_progress_class(qnum, total),
        feedback=feedback,
        message=message,
        selected=selected,
        correct_answer=correct_answer
    )


@app.route("/next", methods=["POST"])
def next_question():
    session["current"] = session.get("current", 0) + 1
    return redirect(url_for("question"))


@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(quiz_data)
    return render_template("result.html", score=score, total=total)


if __name__ == "__main__":
    app.run(debug=True)