from models.ai_model import generate_text
from utils.prompts import explanation_prompt


def explain_topic(topic):

    return generate_text(
        explanation_prompt(topic)
    )