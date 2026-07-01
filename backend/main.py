from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.upload import router as upload_router
from api.chat import router as chat_router


app = FastAPI(
    title="DocuTrust API",
    description="Advanced RAG Document Intelligence Platform",
    version="1.0"
)


# Allow React frontend to communicate with FastAPI
app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)


# Register API routes
app.include_router(
    upload_router
)

app.include_router(
    chat_router
)


# Health check
@app.get("/")
def home():

    return {

        "message": "DocuTrust API running",

        "status": "healthy"

    }