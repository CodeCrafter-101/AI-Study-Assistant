import os
import json
import random
from rag.topic_extractor import extract_topics

from rag.flashcard_prompt import build_flashcard_prompt

from flask import (
    Flask,
    render_template,
    request,
    session
)

from rag.pipeline import process_document
from rag.retriever import retrieve_chunks
from rag.prompts import (
    build_rag_prompt,
    build_explanation_prompt
)
from rag.llm import generate_answer
from rag.storage import load_vector_store
from rag.quiz_prompt import build_quiz_prompt


# ==========================================
# Create Flask App
# ==========================================

app = Flask(__name__)

# app.secret_key = "your_secret_key_here"

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "study-assistant-secret"
)

# ==========================================
# Load Existing Vector Store (if available)
# ==========================================

current_index, current_chunks = load_vector_store()
current_topics = []


# ==========================================
# Home Page
# ==========================================

@app.route("/")
def home():

    return render_template(
        "home.html",
        pdf_uploaded=current_index is not None,
        topics=current_topics
    )

# ==========================================
# Upload PDF
# ==========================================

@app.route("/upload", methods=["POST"])
def upload_pdf():

    global current_index
    global current_chunks

    uploaded_file = request.files["pdf_file"]

    file_path = os.path.join(
        "uploads",
        uploaded_file.filename
    )

    uploaded_file.save(file_path)

    index, chunks = process_document(file_path)

    current_index = index
    current_chunks = chunks

# Extract topics from the uploaded PDF
    global current_topics

    current_topics = extract_topics(
        current_chunks
    )

    return render_template(
        "home.html",
        upload_success=True,
        filename=uploaded_file.filename,
        pdf_uploaded=True,
        topics=current_topics
    )


# ==========================================
# Ask Page
# ==========================================

@app.route("/ask", methods=["GET", "POST"])
def ask():

    global current_index
    global current_chunks

    if current_index is None:

        return render_template(
            "home.html",
            error="Please upload a PDF first."
        )

    if request.method == "GET":

        return render_template(
            "ask.html"
        )

    question = request.form["question"]

    results = retrieve_chunks(
        question,
        current_index,
        current_chunks
    )

    prompt = build_rag_prompt(
        results,
        question
    )

    answer = generate_answer(
        prompt
    )

    return render_template(
        "ask.html",
        answer=answer,
        sources=results,
        question=question
    )


# ==========================================
# Explain Page
# ==========================================

@app.route("/explain", methods=["GET", "POST"])
def explain():

    global current_index
    global current_chunks

    if current_index is None:

        return render_template(
            "home.html",
            error="Please upload a PDF first."
        )

    if request.method == "GET":

        return render_template(
            "explain.html"
        )

    topic = request.form["topic"]

    results = retrieve_chunks(
        topic,
        current_index,
        current_chunks
    )

    prompt = build_explanation_prompt(
        results,
        topic
    )

    explanation = generate_answer(
        prompt
    )

    return render_template(
        "explain.html",
        explanation=explanation,
        sources=results,
        topic=topic
    )


# ==========================================
# Quiz Page
# ==========================================

@app.route("/quiz", methods=["GET", "POST"])
def quiz():

    global current_index
    global current_chunks

    if current_index is None:

        return render_template(
            "home.html",
            error="Please upload a PDF first."
        )

    if request.method == "GET":

        return render_template(
            "quiz.html",
            topics=current_topics
        )

    difficulty = request.form["difficulty"]

    num_questions = int(
        request.form["num_questions"]
    )

    selected_topic = request.form["topic"]

# Generate quiz from entire PDF
    if selected_topic == "Entire PDF":

        results = random.sample(
            current_chunks,
            min(20, len(current_chunks))
        )

# Generate quiz from selected topic
    else:

        results = retrieve_chunks(
            selected_topic,
            current_index,
            current_chunks
        )

    prompt = build_quiz_prompt(
        results,
        difficulty,
        num_questions
    )

    response = generate_answer(
        prompt
    )

    try:

        questions = json.loads(response)

        session["quiz_questions"] = questions

    except Exception:

        return render_template(
            "quiz.html",
            error="AI returned an invalid quiz."
        )

    return render_template(
        "quiz.html",
        questions=questions,
        topics=current_topics,
        selected_topic=selected_topic
    )


# ==========================================
# Check Quiz
# ==========================================

@app.route("/check_quiz", methods=["POST"])
def check_quiz():

    questions = session.get(
    "quiz_questions",
    []
    )

    total_questions = len(
       questions
    )

    score = 0

    results = []

    for i in range(total_questions):

        user_answer = int(
            request.form[f"q{i}"]
        )

        correct_answer = questions[i]["answer"]

        explanation = questions[i]["explanation"]

        is_correct = (
            user_answer == correct_answer
        )

        if is_correct:

            score += 1

        results.append({

            "question_number": i + 1,

            "question": questions[i]["question"],

            "options": questions[i]["options"],

            "correct": is_correct,

            "correct_answer": correct_answer,

            "user_answer": user_answer,

            "explanation": explanation

        })

    return render_template(

        "quiz_result.html",

        score=score,

        total=total_questions,

        results=results

    )


# ==========================================
# Flashcards Page
# ==========================================

@app.route("/flashcards", methods=["GET", "POST"])
def flashcards():

    global current_index
    global current_chunks
    global current_topics

    if current_index is None:

        return render_template(
            "home.html",
            error="Please upload a PDF first."
        )

    # Open Flashcards page
    if request.method == "GET":

        return render_template(
            "flashcards.html",
            topics=current_topics
        )

    # -------------------------
    # Form Data
    # -------------------------

    selected_topic = request.form["topic"]

    num_cards = int(
        request.form["num_cards"]
    )

    # -------------------------
    # Entire PDF
    # -------------------------

    if selected_topic == "Entire PDF":

        results = random.sample(
            current_chunks,
            min(20, len(current_chunks))
        )

    # -------------------------
    # Specific Topic
    # -------------------------

    else:

        results = retrieve_chunks(
            selected_topic,
            current_index,
            current_chunks
        )

    # Limit number of chunks
    results = results[:num_cards]

    prompt = build_flashcard_prompt(
        results,
        selected_topic,
        num_cards
    )

    response = generate_answer(
        prompt
    )
    print(response)

    try:


        cards = json.loads(
            response
        )

        # Never display more than requested
        
        cards = cards[:num_cards]

    except Exception as e:

        print(e)

        return render_template(
            "flashcards.html",
            topics=current_topics,
            error="AI returned invalid flashcards."
        )

    return render_template(
        "flashcards.html",
        flashcards=cards,
        topics=current_topics,
        selected_topic=selected_topic
    )


# ==========================================
# Run Flask
# ==========================================

if __name__ == "__main__":

    app.run(
        debug=True
    )