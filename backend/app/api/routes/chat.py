from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.ai.graph.graph import graph


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):

    message: str


class ChatResponse(BaseModel):

    answer: str


@router.post(
    "",
    response_model=ChatResponse
)
async def chat(request: ChatRequest):

    message = request.message.strip()

    if not message:

        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:

        result = graph.invoke({
            "query": message
        })

        return ChatResponse(
            answer=result["answer"]
        )

    except Exception as error:

        print("CHAT ERROR:", error)

        raise HTTPException(
            status_code=500,
            detail="Unable to process your request"
        )