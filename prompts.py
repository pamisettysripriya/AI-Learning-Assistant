def explanation_prompt(topic):

    return f"""
Explain the topic '{topic}' in simple terms for a beginner student.
"""


def quiz_prompt(topic):

    return f"""
Create 3 multiple choice questions about {topic}.

Return ONLY in this format:

Question: ...
A) ...
B) ...
C) ...
D) ...
Answer: A
"""


def study_plan_prompt(topic):

    return f"""
Create a learning roadmap for {topic}.

Include:
Beginner topics
Intermediate topics
Advanced topics
"""