from models.ai_model import generate_text
from utils.prompts import study_plan_prompt


def generate_study_plan(topic):

    return generate_text(
        study_plan_prompt(topic)
    )