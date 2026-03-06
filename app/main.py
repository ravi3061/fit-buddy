
import logging
from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from .models import User, Plan
from .ai_generator import generate_plan, generate_tip
from .updated_plan import regenerate_plan


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s"
)
logger = logging.getLogger(__name__)


Base.metadata.create_all(bind=engine)


app = FastAPI(title="FitBuddy", description="AI-powered personalized workout plan generator")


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
    logger.info("Home page accessed")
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
    logger.info(f"Generating plan for: {name}, age={age}, weight={weight}, goal={goal}, intensity={intensity}")

    # --- Input Validation ---
    if not name or len(name.strip()) < 2:
        raise HTTPException(status_code=400, detail="Name must be at least 2 characters.")
    if age < 10 or age > 100:
        raise HTTPException(status_code=400, detail="Age must be between 10 and 100.")
    if weight < 30 or weight > 300:
        raise HTTPException(status_code=400, detail="Weight must be between 30 and 300 kg.")
    if goal not in ["weight loss", "muscle gain", "endurance", "general wellness"]:
        raise HTTPException(status_code=400, detail="Invalid fitness goal selected.")
    if intensity not in ["low", "medium", "high"]:
        raise HTTPException(status_code=400, detail="Intensity must be low, medium, or high.")

    db = SessionLocal()

    # Generate 7-day AI workout plan
    plan_text = generate_plan(name, age, weight, goal, intensity)

    # Generate AI-powered nutrition/recovery tip based on goal (Scenario 3)
    tip = generate_tip(goal)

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
    user_id_val = user.id
    db.close()

    logger.info(f"Plan saved for user_id={user_id_val}")

    return templates.TemplateResponse(
        "plan.html",
        {
            "request": request,
            "plan": plan_text,
            "tip": tip,
            "user_id": user_id_val,
            "name": name,
            "goal": goal,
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
    logger.info(f"Feedback received for user_id={user_id}: {feedback}")

    if not feedback or len(feedback.strip()) < 5:
        raise HTTPException(status_code=400, detail="Please provide more detailed feedback (at least 5 characters).")

    db = SessionLocal()

    # Find existing plan
    plan = db.query(Plan).filter(Plan.user_id == user_id).first()

    if not plan:
        db.close()
        raise HTTPException(status_code=404, detail="Plan not found. Please generate a new plan.")

    # Find user for name/goal context
    user = db.query(User).filter(User.id == user_id).first()

    # Generate updated plan using AI
    updated_plan_text = regenerate_plan(plan.workout_plan, feedback)

    # Save updated plan
    plan.workout_plan = updated_plan_text
    db.commit()
    
    plan_tip = plan.tip
    user_name = user.name if user else ""
    user_goal = user.goal if user else ""
    db.close()

    logger.info(f"Plan updated for user_id={user_id}")

    return templates.TemplateResponse(
        "plan.html",
        {
            "request": request,
            "plan": updated_plan_text,
            "tip": plan_tip,
            "user_id": user_id,
            "name": user_name,
            "goal": user_goal,
        }
    )