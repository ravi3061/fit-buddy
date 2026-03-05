import google.generativeai as genai

genai.configure(api_key="AIzaSyC1dUVwMkSZWP24lDkfbyGcfZ5zT2xBDtM")

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_plan(name, age, weight, goal, intensity):

    prompt = f"""
    Create a 7 day workout plan.

    Name: {name}
    Age: {age}
    Weight: {weight}
    Goal: {goal}
    Workout Intensity: {intensity}

    Give day wise workout plan.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print("AI Error:", e)
        return "AI plan generation failed."