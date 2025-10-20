from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import excel, ai_analysis
from dotenv import load_dotenv
import os

# Load .env from backend folder
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

app = FastAPI(title="Fina-AI Enterprise - MVP Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(excel.router, prefix="/excel")
app.include_router(ai_analysis.router, prefix="/ai")

@app.get("/")
async def root():
    return {"message":"Fina-AI Enterprise backend (MVP) is running"}
