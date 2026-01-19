from typing import List
from app.models import User

def calculate_distance(user_skills: dict, target_skills: dict) -> int:
    return (
        abs(user_skills["dev_skill"] - target_skills["dev_skill"]) +
        abs(user_skills["db_skill"] - target_skills["db_skill"]) +
        abs(user_skills["infra_skill"] - target_skills["infra_skill"])
    )

def find_best_match(users: List[User], target_skills: dict) -> User | None:
    if not users:
        return None

    best_user = None
    min_distance = float("inf")

    for user in users:
        distance = calculate_distance(user.skills, target_skills)
        if distance < min_distance:
            min_distance = distance
            best_user = user

    return best_user
