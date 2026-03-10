from fastapi import APIRouter, HTTPException
from bson import ObjectId

from app.db.mongodb import sessions_collection, questions_collection
from app.models.session import SubmitAnswer
from app.services.adaptive_engine import update_ability, get_next_question

router = APIRouter()


@router.post("/submit-answer")
def submit_answer(data: SubmitAnswer):

    session = sessions_collection.find_one(
        {"session_id": data.session_id}
    )

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    question = questions_collection.find_one(
        {"_id": ObjectId(data.question_id)}
    )

    correct = data.selected_answer == question["correct_answer"]

    new_ability = update_ability(
        session["ability_score"],
        question["difficulty"],
        correct
    )

    answer_record = {
        "question_id": data.question_id,
        "correct": correct,
        "difficulty": question["difficulty"],
        "topic": question["topic"]
    }

    sessions_collection.update_one(
        {"session_id": data.session_id},
        {
            "$push": {"answers": answer_record},
            "$set": {"ability_score": new_ability}
        }
    )

    return {
        "correct": correct,
        "new_ability_score": new_ability
    }

from collections import defaultdict
from app.services.ai_service import generate_study_plan


@router.get("/session/result")
def session_result(session_id: str):

    session = sessions_collection.find_one({"session_id": session_id})

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    answers = session.get("answers", [])

    topic_stats = defaultdict(lambda: {"correct":0, "total":0})

    for ans in answers:

        topic = ans["topic"]

        topic_stats[topic]["total"] += 1

        if ans["correct"]:
            topic_stats[topic]["correct"] += 1

    accuracy = {}

    topics_missed = []

    for topic, stats in topic_stats.items():

        acc = stats["correct"] / stats["total"]

        accuracy[topic] = f"{round(acc*100)}%"

        if acc < 0.5:
            topics_missed.append(topic)

    ability = session["ability_score"]

    study_plan = generate_study_plan(
        topics_missed,
        ability,
        accuracy
    )

    return {
        "session_id": session_id,
        "ability_score": ability,
        "accuracy_by_topic": accuracy,
        "weak_topics": topics_missed,
        "study_plan": study_plan
    }