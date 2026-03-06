import google.generativeai as genai
import logging

logger = logging.getLogger(__name__)

genai.configure(api_key="AIzaSyCKhGGgrFlWDwqoFJn1G_LRaQLT9K5IvQ4")

model = genai.GenerativeModel("gemini-2.0-flash")


def generate_plan(name: str, age: int, weight: int, goal: str, intensity: str) -> str:
    prompt = f"""
    You are a professional fitness trainer. Create a personalized 7-day workout plan for the following individual:

    Name: {name}
    Age: {age}
    Weight: {weight} kg
    Fitness Goal: {goal}
    Workout Intensity: {intensity}

    Format the plan clearly as:
    Day 1: [Workout Name] - [Description]
    Day 2: [Workout Name] - [Description]
    ...and so on for all 7 days.

    Tailor the plan specifically to the user's goal and intensity level.
    Keep it practical, motivating, and realistic.
    """

    try:
        response = model.generate_content(prompt)
        logger.info(f"Workout plan generated for user: {name}")
        return response.text
    except Exception as e:
        logger.error(f"AI Error in generate_plan: {e}")
        return """
Day 1: Cardio Kickoff - 30 min jogging + 10 min stretching
Day 2: Full Body Strength - Squats, push-ups, rows (3 sets each)
Day 3: Active Recovery - 30 min brisk walk + yoga
Day 4: HIIT Blast - 20 min high intensity intervals
Day 5: Upper Body Focus - Chest press, shoulder press, triceps
Day 6: Endurance Run - 45 min steady-pace run
Day 7: Rest & Recovery - Light stretching only
        """


def generate_tip(goal: str) -> str:
    """Generate a personalized nutrition/recovery tip based on the user's goal."""
    tip_prompts = {
        "weight loss": "Give a concise, practical nutrition tip (2-3 sentences) for someone focused on weight loss through exercise.",
        "muscle gain": "Give a concise, practical nutrition tip (2-3 sentences) for someone trying to build muscle and gain strength.",
        "endurance": "Give a concise, practical nutrition and hydration tip (2-3 sentences) for an athlete focused on endurance training.",
        "general wellness": "Give a concise, practical nutrition and recovery tip (2-3 sentences) for someone focused on general health and wellness.",
    }

    prompt = tip_prompts.get(
        goal.lower(),
        f"Give a concise, practical fitness nutrition tip (2-3 sentences) for someone with the goal: {goal}."
    )

    try:
        response = model.generate_content(prompt)
        logger.info(f"Nutrition tip generated for goal: {goal}")
        return response.text
    except Exception as e:
        logger.error(f"AI Error in generate_tip: {e}")
        # Fallback tips by goal
        fallbacks = {
            "weight loss": "Focus on a calorie deficit by prioritizing lean proteins and vegetables. Stay hydrated and avoid sugary drinks. Eat smaller, frequent meals to keep your metabolism active.",
            "muscle gain": "Consume 1.6–2.2g of protein per kg of body weight daily. Include protein-rich foods like eggs, chicken, and legumes in your post-workout meal to accelerate muscle repair.",
            "endurance": "Carbohydrates are your fuel — eat complex carbs like oats and whole grains. Hydrate consistently and consider electrolyte drinks during long sessions.",
            "general wellness": "Aim for a balanced diet rich in whole foods, vegetables, and lean proteins. Stay hydrated with at least 8 glasses of water daily and prioritize 7–8 hours of sleep.",
        }
        return fallbacks.get(goal.lower(), "Stay hydrated, eat balanced meals, and ensure 7-8 hours of sleep for optimal recovery.")

    