import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-pro")

def regenerate_plan(old_plan, feedback):

    prompt = f"""
    Update the workout plan based on feedback.

    Old Plan:
    {old_plan}

    Feedback:
    {feedback}

    Generate improved 7 day workout plan.
    """

    response = model.generate_content(prompt)

    return response.text