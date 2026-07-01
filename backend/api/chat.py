from fastapi import APIRouter

from rag.retriever import search_documents
from rag.llm import generate_answer


router = APIRouter()


@router.post("/chat")
async def chat(question: str):

    try:

        context = search_documents(question)

        answer = generate_answer(
            question,
            context
        )

        return {
            "question": question,
            "answer": answer
        }


    except Exception as e:

        return {
            "error": str(e)
        }