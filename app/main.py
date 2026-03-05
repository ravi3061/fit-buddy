
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from .models import User, Plan
from .ai_generator import generate_plan
from .updated_plan import regenerate_plan


Base.metadata.create_all(bind=engine)


app = FastAPI()


templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    # Show the main HTML form
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/generate-plan", response_class=HTMLResponse)
def generate_plan_route(
    request: Request,
    name: str = Form(...),
    age: int = Form(...),
    weight: int = Form(...),
    goal: str = Form(...),
    intensity: str = Form(...)
):

    db = SessionLocal()

    
    plan_text = generate_plan(name, age, weight, goal, intensity)
    plan_text = f"""
    Day 1: Cardio
    Day 2: Strength Training
    Day 3: Yoga
    Day 4: HIIT
    Day 5: Upper Body
    Day 6: Lower Body
    Day 7: Rest
    """

    # Generate simple tip
    tip = f"Tip for {goal}: Stay hydrated and maintain balanced nutrition."

    # Save user in database
    user = User(
        name=name,
        age=age,
        weight=weight,
        goal=goal,
        intensity=intensity
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    # Save generated plan
    plan = Plan(
        user_id=user.id,
        workout_plan=plan_text,
        tip=tip
    )

    db.add(plan)
    db.commit()

    # Show result page
    return templates.TemplateResponse(
        "plan.html",
        {
            "request": request,
            "plan": plan_text,
            "tip": tip,
            "user_id": user.id
        }
    )


# ================================
# Feedback Route (Update Plan)
# ================================

@app.post("/feedback", response_class=HTMLResponse)
def update_plan(
    request: Request,
    user_id: int = Form(...),
    feedback: str = Form(...)
):

    db = SessionLocal()

    # Find existing plan
    plan = db.query(Plan).filter(Plan.user_id == user_id).first()

    # Generate updated plan using AI
    updated_plan = regenerate_plan(plan.workout_plan, feedback)

    # Save updated plan
    plan.workout_plan = updated_plan
    db.commit()

    return templates.TemplateResponse(
        "plan.html",
        {
            "request": request,
            "plan": updated_plan,
            "tip": plan.tip,
            "user_id": user_id
        }
    )