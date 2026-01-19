from fastapi import FastAPI, HTTPException
from app.schemas import UserCreate, SkillRequest
from app.models import User
from app.services import find_best_match

app = FastAPI(title="Backend Similarity API")

users_db = []

@app.post("/user")
def create_user(user: UserCreate):
    new_user = User(
        name=user.name,
        email=user.email,
        skills=user.skills.dict()
    )
    users_db.append(new_user)
    return {"message": "User registered successfully"}

@app.post("/match")
def match_user(skills: SkillRequest):
    best_match = find_best_match(users_db, skills.dict())

    if not best_match:
        raise HTTPException(status_code=404, detail="No users available")

    return {
        "best_match": {
            "name": best_match.name,
            "email": best_match.email,
            "skills": best_match.skills
        }
    }
