import math
from app.db.mongodb import questions_collection


def probability_correct(ability, difficulty):

    return 1 / (1 + math.exp(-(ability - difficulty)))


def update_ability(ability, difficulty, correct):

    p = probability_correct(ability, difficulty)

    if correct:
        ability = ability + 0.1 * (1 - p)
    else:
        ability = ability - 0.1 * p

    return max(0.1, min(1.0, ability))


def get_next_question(ability, answered_ids):

    questions = list(
        questions_collection.find(
            {"_id": {"$nin": answered_ids}}
        )
    )

    if not questions:
        return None

    question = min(
        questions,
        key=lambda q: abs(q["difficulty"] - ability)
    )

    question["_id"] = str(question["_id"])

    return question