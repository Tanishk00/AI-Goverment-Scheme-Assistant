from fastapi import APIRouter
from database import SessionLocal
from models import User

router = APIRouter()

@router.post("/user")
def create_user(email: str):
    db = SessionLocal()

    #Check if user already exists
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        return{
            "msg":"User already exists",
            "user_id":existing_user.id,
            "role":existing_user.role
        }
    user = User(email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"msg":"User created","user_id": user.id, "role": user.role}
