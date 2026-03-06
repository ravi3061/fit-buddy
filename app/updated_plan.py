import google.generativeai as genai
import logging

logger = logging.getLogger(__name__)

genai.configure(api_key="AIzaSyCJY2-CZSzRVu4rI2gtzNfb2Hk5Tm0H4PY")

model = genai.GenerativeModel("gemini-2.0-flash")

def regenerate_plan(old_plan: str, feedback: str) -> str:
    prompt = f"""
    You are a professional fitness trainer. A user has given feedback on their current workout plan.
    Please update the workout plan based on their feedback.

    Existing Workout Plan:
    {old_plan}

    User Feedback:
    {feedback}

    Generate an improved, structured 7-day workout plan. Format it clearly as:
    Day 1: [workout]
    Day 2: [workout]
    ...and so on.
    Keep it practical and motivating.
    """

    try:
        response = model.generate_content(prompt)
        logger.info("Plan regenerated successfully via AI.")
        return response.text
    except Exception as e:
        logger.error(f"AI Error in regenerate_plan: {e}")
        return f"""
(Updated Plan based on your feedback: "{feedback}")
Day 1: Modified Cardio - 35 min run
Day 2: Upper Body Strength Training
Day 3: Core & Flexibility Work
Day 4: Adjusted HIIT - 25 min
Day 5: Lower Body Strength
Day 6: Light Activity / Walk
Day 7: Rest & Recovery
        """