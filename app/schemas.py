from pydantic import BaseModel, EmailStr, Field

class Skills(BaseModel):
    dev_skill: int = Field(..., ge=0, le=100)
    db_skill: int = Field(..., ge=0, le=100)
    infra_skill: int = Field(..., ge=0, le=100)

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    skills: Skills

class SkillRequest(BaseModel):
    dev_skill: int = Field(..., ge=0, le=100)
    db_skill: int = Field(..., ge=0, le=100)
    infra_skill: int = Field(..., ge=0, le=100)
