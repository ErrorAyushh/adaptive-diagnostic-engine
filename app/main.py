from fastapi import FastAPI
from app.routes.session_routes import router as session_router
from app.routes.quiz_routes import router as quiz_router

app = FastAPI(title="Adaptive Diagnostic Engine")

app.include_router(session_router)
app.include_router(quiz_router)

@app.get("/")
def home():
    return {"message": "Adaptive Diagnostic Engine Running"}