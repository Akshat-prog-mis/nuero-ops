# main.py

# main.py

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from db import SessionLocal, engine
from models.full_kitting_model import Base as FKBase, FG
from models.user_model import Base as UserBase, User, RoleEnum

app = FastAPI()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Combine both Base classes only once for create_all
FKBase.metadata.create_all(bind=engine)
UserBase.metadata.create_all(bind=engine)

# Dependency: Get DB Session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🛠 Optional: Seed some FG data once
@app.on_event("startup")
def seed_fg():
    db = SessionLocal()
    if not db.query(FG).first():
        new_fg = FG(item_name="T-shirt", sku="TSH001", client_name="Zara")
        db.add(new_fg)
        db.commit()
        print("🎯 Inserted FG successfully!")
    db.close()

# 👤 Create User
@app.post("/users/", status_code=201)
def create_user(
    username: str, 
    password: str, 
    full_name: str, 
    role: RoleEnum,
    db: Session = Depends(get_db)
):
    # Check if user exists
    if db.query(User).filter(User.username == username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    hashed_pw = pwd_context.hash(password)
    user = User(
        username=username,
        hashed_password=hashed_pw,
        full_name=full_name,
        role=role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {
        "id": user.id,
        "username": user.username,
        "role": user.role
    }

# 🔍 List all users
@app.get("/users/")
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()
