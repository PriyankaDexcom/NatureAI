from agents.curriculum_agent import get_curriculum
from agents.activity_agent import suggest_activities
from agents.coach_agent import create_plan

def generate_growth_plan(profile):

    curriculum = get_curriculum(profile["grade"])

    activities = suggest_activities(
        profile["interests"]
    )

    plan = create_plan(
        profile,
        curriculum,
        activities
    )

    return {

        "curriculum":curriculum,

        "activities":activities,

        "plan":plan

    }