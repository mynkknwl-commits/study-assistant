from fastapi import FastAPI
from app.api.routers.pdf import router as pdf_router
from app.api.routers.flashcard import router as flash_router
from app.api.routers.quiz import router as quiz_router
from app.api.routers.summary import router as summary_router
from app.api.routers.agent import router as agent_router
from app.api.routers.auth import router as auth_router



app = FastAPI(title="AI Study Assistant")


app.include_router(pdf_router)

app.include_router(flash_router)

app.include_router(quiz_router)

app.include_router(summary_router)

app.include_router(agent_router)

app.include_router(auth_router)

@app.get("/health")
def health():
 return{"status":"healthy"}
 