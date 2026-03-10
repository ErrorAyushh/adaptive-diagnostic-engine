from pydantic import BaseModel


class SubmitAnswer(BaseModel):

    session_id: str

    question_id: str

    selected_answer: str