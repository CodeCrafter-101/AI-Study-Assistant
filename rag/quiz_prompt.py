def build_quiz_prompt(context, difficulty, num_questions):

    context_text = "\n\n".join(context)

    prompt = f"""
You are an AI Quiz Generator.

Use ONLY the context provided below.

Generate exactly {num_questions} multiple-choice questions.

Difficulty: {difficulty}

Return ONLY valid JSON.

The JSON format MUST be:

[
    {{
        "question":"...",
        "options":[
            "Option A",
            "Option B",
            "Option C",
            "Option D"
        ],
        "answer":1,
        "explanation":"..."
    }}
]

Rules:

- answer is the index of the correct option.
- Index starts from 0.
- Exactly four options.
- No markdown.
- No ```json.
- No text before or after the JSON.

Context:

{context_text}
"""

    return prompt