def build_rag_prompt(context_chunks, question):

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are an AI Study Assistant.

Answer the user's question ONLY using the context below.

If the answer is not present in the context, reply:

"I couldn't find the answer in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt

def build_explanation_prompt(context_chunks, topic):

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are an experienced Computer Science teacher.

Use ONLY the context below.

Explain the topic in simple language.

Include:

- Definition
- Why it is important
- Real-world analogy
- Example

If the topic is not found, reply:

"I couldn't find this topic in the uploaded document."

Context:
{context}

Topic:
{topic}

Explanation:
"""

    return prompt