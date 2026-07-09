import json

from rag.llm import generate_answer


def extract_topics(chunks):
    """
    Extract the main study topics from the uploaded PDF.
    Returns a list of topic names.
    """

    # Use only the first few chunks to stay within token limits
    context = "\n\n".join(chunks[:10])

    prompt = f"""
You are an AI Study Assistant.

Your task is to identify the main study topics from the document below.

Return ONLY valid JSON.

Example:

[
    "Operating System",
    "Process Management",
    "Memory Management",
    "File System Management",
    "Device Management"
]

Rules:

- Return between 5 and 15 topics.
- Keep topic names short.
- Remove duplicates.
- Do not explain anything.
- Do not use markdown.
- Return ONLY the JSON list.

Document:

{context}
"""

    response = generate_answer(prompt)

    try:

        topics = json.loads(response)

        if not isinstance(topics, list):
            return []

        # Remove duplicates while preserving order
        unique_topics = []

        for topic in topics:

            topic = topic.strip()

            if topic and topic not in unique_topics:

                unique_topics.append(topic)

        return unique_topics

    except Exception:

        return []