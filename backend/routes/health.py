from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def health():
    return {"message": "RAG chatbot API running"}