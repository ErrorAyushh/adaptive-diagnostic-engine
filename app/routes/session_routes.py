import uuid
from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.db.mongodb import sessions_collection
from app.services.adaptive_engine import get_next_question


router = APIRouter()


@router.post("/session/start")
def start_session():

    session_id = str(uuid.uuid4())

    session = {
        "session_id": session_id,
        "ability_score": 0.5,
        "answers": [],
        "current_difficulty": 0.5,
        "status": "active"
    }

    sessions_collection.insert_one(session)

    question = get_next_question(0.5, [])

    return {
        "session_id": session_id,
        "question": question
    }


@router.get("/next-question")
def next_question(session_id: str):

    session = sessions_collection.find_one({"session_id": session_id})

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    ability = session["ability_score"]

    answered_ids = [
        ObjectId(ans["question_id"])
        for ans in session.get("answers", [])
    ]

    question = get_next_question(ability, answered_ids)

    if not question:
        return {"message": "No more questions"}

    return question