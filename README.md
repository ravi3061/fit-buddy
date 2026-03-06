.

🏋️ FitBuddy – AI Fitness Planner

FitBuddy is a web-based AI fitness assistant that generates personalized workout plans and fitness tips based on a user's fitness goals. The application uses FastAPI and Google Gemini AI to create customized 7-day workout routines tailored to each user's needs.

The platform helps users achieve their fitness goals such as weight loss, muscle gain, or general wellness by providing structured workout plans and helpful nutrition or recovery tips.

🚀 Features

✔ Generate personalized 7-day workout plans using AI
✔ Collect user details such as name, age, weight, goal, and workout intensity
✔ Provide nutrition and recovery tips based on fitness goals
✔ Allow users to submit feedback to improve their workout plan
✔ Store user profiles and plans in SQLite database
✔ Simple and clean web interface using HTML and CSS
✔ Fast and efficient backend powered by FastAPI

🧠 Project Scenarios
Scenario 1: Workout Plan Generation

A user enters their personal details such as name, age, weight, fitness goal, and workout intensity.
The system processes the input and generates a custom 7-day workout plan tailored to the user's needs.

Scenario 2: Plan Improvement with Feedback

Users can provide feedback such as:

“Add more cardio exercises”

“Include rest days”

The system regenerates the workout plan using this feedback to make it more suitable.

Scenario 3: Nutrition and Recovery Tips

FitBuddy also provides fitness tips based on the selected goal.
For example:

For muscle gain → Eat protein after workouts

For weight loss → Maintain a calorie deficit and stay hydrated

🛠 Technologies Used

FastAPI – Backend framework

Google Gemini AI – AI plan generation

SQLite – Database storage

HTML – User interface

CSS – Styling and design

Python – Programming language

📂 Project Structure
fitbuddy
│
├── app
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── ai_generator.py
│   ├── updated_plan.py
│
├── templates
│   ├── index.html
│   ├── plan.html
│
├── static
│   └── style.css
│
├── requirements.txt
└── README.md
