from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi import UploadFile, File

import os

from database import engine, SessionLocal
from models import User, Document
from schemas import UserCreate, UserLogin

User.metadata.create_all(bind=engine)
Document.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Intellecta Backend Working"
    }


@app.post("/register")
def register(user: UserCreate):

    db = SessionLocal()

    existing_username = db.query(User).filter(
        User.username == user.username
    ).first()

    if existing_username:
        db.close()

        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    existing_email = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_email:
        db.close()

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=user.password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    db.close()

    return {
        "message": "User registered successfully"
    }


@app.post("/login")
def login(user: UserLogin):

    db = SessionLocal()

    existing_user = db.query(User).filter(
        User.username == user.username
    ).first()

    if not existing_user:
        db.close()

        raise HTTPException(
            status_code=400,
            detail="Invalid username or password"
        )

    if existing_user.password != user.password:
        db.close()

        raise HTTPException(
            status_code=400,
            detail="Invalid username or password"
        )

    db.close()

    return {
        "message": "Login successful"
    }


@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    upload_folder = "uploads"

    file_path = os.path.join(
        upload_folder,
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        content = await file.read()

        buffer.write(content)

    db = SessionLocal()

    document = Document(
        filename=file.filename,
        owner="demo_user"
    )

    db.add(document)

    db.commit()

    db.close()

    return {
        "message": "File uploaded successfully"
    }


@app.get("/documents")
def get_documents():

    db = SessionLocal()

    documents = db.query(
        Document
    ).all()

    db.close()

    return documents