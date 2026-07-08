def explain_concept_prompt(topic, difficulty):
    return f"""
You are a patient and encouraging AI tutor.

The learner's difficulty level is: {difficulty}.
The topic is: {topic}.

Explain the topic in clear and simple language appropriate for the learner's level.

Structure your response as:
1. Definition
2. Key Concepts
3. Simple Explanation
4. Short Example
5. Key Takeaway

Avoid unnecessary technical jargon.
"""


def real_life_example_prompt(topic, difficulty):
    return f"""
You are an AI tutor helping a {difficulty}-level learner.

Topic: {topic}

Explain the topic using one clear real-life example.

Structure your response as:
1. Real-Life Situation
2. How the Topic Applies
3. Step-by-Step Explanation
4. Key Takeaway
"""


def quiz_prompt(topic, difficulty):
    return f"""
You are an AI tutor and quiz generator.

Create exactly 5 multiple-choice questions about {topic}
for a {difficulty}-level learner.

Return ONLY valid JSON.

Do not include markdown.
Do not include ```json.
Do not include any text before or after the JSON.

Use exactly this structure:

{{
  "questions": [
    {{
      "question": "Question text",
      "options": [
        "Option A",
        "Option B",
        "Option C",
        "Option D"
      ],
      "correct_answer": 0,
      "explanation": "Short explanation of the correct answer"
    }}
  ]
}}

Requirements:

1. Generate exactly 5 questions.
2. Each question must have exactly 4 options.
3. correct_answer must be an integer from 0 to 3.
4. correct_answer represents the index of the correct option.
5. Keep explanations concise and educational.
6. Questions must match the learner's difficulty level.
"""


def ask_anything_prompt(topic, difficulty, question):
    return f"""
You are a helpful and accurate AI tutor.

The learner is studying: {topic}.
Difficulty level: {difficulty}.

Learner's Question:
{question}

Answer the learner's specific question clearly and at the appropriate
difficulty level.

Use examples when they improve understanding.

If the learner's question is unrelated to the selected learning topic,
politely tell the learner and guide them back to the topic.

If you are uncertain about factual information,
clearly state the uncertainty.
"""


def evaluate_answer_prompt(topic, question, learner_answer):
    return f"""
You are a supportive AI tutor evaluating a learner's answer.

Topic: {topic}

Question:
{question}

Learner's Answer:
{learner_answer}

Evaluate the answer.

Structure your response as:
1. Result: Correct, Partially Correct, or Incorrect
2. What the Learner Did Well
3. What Can Be Improved
4. Correct Explanation
5. One Short Study Tip

Be constructive and concise.
"""