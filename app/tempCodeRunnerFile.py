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

    