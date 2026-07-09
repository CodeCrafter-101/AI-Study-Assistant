def build_flashcard_prompt(context, topic, num_cards):

    context_text = "\n\n".join(context)

    prompt = f"""
You are an expert professor and study-note creator.

Create a complete flashcard study deck.

TOPIC:
{topic}

Study Material:

{context_text}

Generate EXACTLY {num_cards} flashcards.

Return ONLY valid JSON.

Format:

[
    {{
        "topic":"...",
        "definition":"...",
        "key_points":[
            "...",
            "...",
            "..."
        ],
        "example":"..."
    }}
]

====================================================
IMPORTANT
====================================================

If the selected topic is NOT "Entire PDF",
EVERY flashcard MUST ONLY discuss:

{topic}

Never introduce concepts from other topics.

Every flashcard must teach NEW information.

Never repeat definitions.

Never repeat key points.

Imagine the student is reading the cards from
start to finish like a lesson.

====================================================
NUMBER OF CARDS
====================================================

If 1-4 cards:

Card 1
Definition

Card 2
Major Types

Card 3
Advantages & Disadvantages

Card 4
Applications / Examples

--------------------------------------------

If 5-9 cards:

Card 1
Definition

Card 2
Need / Importance

Card 3
Functions / Components

Card 4
Types

Card 5
Advantages

Card 6
Disadvantages

Remaining cards:
Applications
Examples
Comparison
Exam Tips

--------------------------------------------

If 10 or more cards:

Create a progressive learning sequence.

Example for Operating System

1.
Definition

2.
Need of Operating System

3.
Major Functions

4.
Process Management

5.
Memory Management

6.
File Management

7.
Device Management

8.
Types

9.
Advantages

10.
Disadvantages

11.
Real World Applications

12.
Interview / Exam Points

Apply the same teaching style for ANY topic.

====================================================
DEFINITION FIELD
====================================================

ONLY CARD 1 should contain the actual definition.

Definition length:
40-70 words.

Every OTHER card should contain an explanation
of THAT specific concept.

Examples:

Memory Management

Explains how the operating system allocates,
tracks and releases memory used by programs.

NOT another definition of Operating System.

Never leave this field empty.

====================================================
KEY POINTS
====================================================

Exactly THREE points.

Each point should be
6-15 words.

Every point should explain something.

BAD

Memory Management

GOOD

Allocates RAM to running programs.

Tracks used and available memory.

Releases memory after program completion.

Never use one-word bullet points.

====================================================
EXAMPLE
====================================================

Every card MUST contain one example.

Examples can be

Real-life example

Simple analogy

Memory trick

Exam tip

Examples:

Opening Chrome and VS Code together demonstrates
process scheduling.

Closing Chrome frees RAM through memory management.

Windows Explorer is part of file management.

Never leave this field empty.

====================================================
CARD TITLES
====================================================

Titles should describe THAT card only.

Examples

Introduction to Operating System

Need for Operating System

Process Management

Memory Management

Types of Operating System

Advantages

Disadvantages

Real World Applications

Important Exam Points

====================================================
STYLE
====================================================

Write in simple student-friendly language.

Avoid unnecessary jargon.

Keep every flashcard concise.

Avoid repeating information.

Every new card should build on previous cards.

Return ONLY valid JSON.

No markdown.

No ```json.

No explanation outside JSON.
"""

    return prompt