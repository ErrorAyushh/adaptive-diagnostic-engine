# AI-Driven Adaptive Diagnostic Engine

## Overview

This project implements a **1-Dimensional Adaptive Testing Prototype** that dynamically adjusts question difficulty based on a student's performance. Instead of presenting the same questions to every student, the system continuously estimates the student's ability level and selects questions that best match their proficiency.

The goal of this project is to demonstrate how **adaptive algorithms and AI-powered insights** can create smarter and more personalized learning assessments.

The backend is built using **FastAPI**, data is stored in **MongoDB**, and **OpenAI** is integrated to generate a personalized study plan based on the student's performance.

---

# Tech Stack

* **Backend:** Python (FastAPI)
* **Database:** MongoDB
* **AI Integration:** OpenAI API
* **Server:** Uvicorn
* **Data Modeling:** Pydantic

---

# System Architecture

```
Student / Tester
       │
       ▼
FastAPI Backend
       │
       ├── Adaptive Engine (IRT Algorithm)
       │
       ├── MongoDB Database
       │      ├ questions
       │      └ user_sessions
       │
       └── OpenAI API
               │
               ▼
     Personalized Study Plan
```

---

# Adaptive Algorithm Logic

The system uses a simplified **Item Response Theory (IRT) – Rasch Model** to estimate the student's ability level.

### Probability of Correct Answer

```
P(correct) = 1 / (1 + exp(-(ability - difficulty)))
```

Where:

* **ability** represents the estimated skill level of the student
* **difficulty** represents the difficulty level of the question

### Ability Score Update

If the student answers correctly:

```
ability = ability + 0.1 * (1 - P(correct))
```

If the student answers incorrectly:

```
ability = ability - 0.1 * P(correct)
```

This ensures that the ability score gradually adjusts toward the student's true skill level.

### Question Selection

The next question is selected using:

```
min |difficulty - ability|
```

This means the system selects the question whose difficulty is **closest to the student's current ability score**, ensuring the test adapts dynamically.

---

# Database Design

## Questions Collection

Stores GRE-style questions used in the adaptive test.

Example document:

```
{
  "question_text": "Solve: 2x + 3 = 7",
  "options": ["1","2","3","4"],
  "correct_answer": "2",
  "difficulty": 0.3,
  "topic": "Algebra",
  "tags": ["linear"]
}
```

Key fields:

* **difficulty** – Used for adaptive question selection
* **topic** – Used for performance analysis
* **tags** – Additional metadata

---

## User Sessions Collection

Tracks each student's test progress.

```
{
  "session_id": "...",
  "ability_score": 0.5,
  "answers": [],
  "status": "active"
}
```

This collection allows the system to:

* track answered questions
* update ability score
* calculate topic accuracy
* generate personalized feedback

---

# API Documentation

### Start Test Session

```
POST /session/start
```

Creates a new session and returns the first adaptive question.

---

### Submit Answer

```
POST /submit-answer
```

Request body:

```
{
  "session_id": "...",
  "question_id": "...",
  "selected_answer": "..."
}
```

Updates ability score using the adaptive algorithm.

---

### Get Next Adaptive Question

```
GET /next-question?session_id=...
```

Returns the next question based on the student's updated ability score.

---

### Get Final Result and Study Plan

```
GET /session/result?session_id=...
```

Returns:

* final ability score
* topic accuracy
* weak topics
* AI-generated study plan

---

# How to Run the Project

### 1. Clone the Repository

```
git clone https://github.com/YOUR_USERNAME/adaptive-diagnostic-engine.git
cd adaptive-diagnostic-engine
```

---

### 2. Create Virtual Environment

```
python -m venv venv
```

Activate environment (Windows):

```
venv\Scripts\activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file:

```
MONGO_URI=mongodb://localhost:27017
DB_NAME=adaptive_engine
OPENAI_API_KEY=your_api_key
```

---

### 5. Seed the Question Database

```
python -m app.seed
```

This will insert GRE-style questions into MongoDB.

---

### 6. Run the Server

```
uvicorn app.main:app --reload
```

---

### 7. Test the API

Open Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

# Example Test Flow

1. `POST /session/start`
2. `POST /submit-answer`
3. `GET /next-question`
4. Repeat steps 2–3 until the test completes
5. `GET /session/result`

---

# AI Log

AI tools such as **ChatGPT** were used during development to accelerate the implementation process. These tools assisted with:

* structuring the FastAPI project architecture
* generating sample GRE-style questions for the database
* integrating the OpenAI API for generating personalized study plans
* debugging MongoDB queries and routing issues

However, several components required manual implementation and debugging, including:

* correctly implementing the adaptive algorithm using the Rasch model
* designing the MongoDB schema for session tracking
* ensuring question selection logic worked correctly with difficulty levels

The final system was manually tested through the FastAPI Swagger interface to ensure the adaptive testing workflow functions correctly.

---

# Conclusion

This project demonstrates how **adaptive algorithms and large language models can work together to build intelligent educational systems**. The prototype shows how a backend service can dynamically assess student proficiency and generate personalized learning guidance.

Although this is a simplified implementation, the architecture can easily be extended into a full adaptive learning platform with a frontend interface, more advanced IRT models, and richer analytics.
