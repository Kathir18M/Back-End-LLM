from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.ai.llm import (
    generate_response,
    stream_response
)

from app.ai.chain import chain_response

router = APIRouter()


@router.get("/chat")
def chat(q: str, mode: str):

    return generate_response(q, mode)


@router.get("/chat/stream")
def chat_stream(q: str, mode: str):

    return StreamingResponse(

        stream_response(q, mode),

        media_type="text/plain"

    )


@router.get("/chat/chain")
def chat_chain(q: str, mode: str):

    return chain_response(q, mode)

@router.get("/memory")
def memory():

    return get_history()


@router.post("/memory/clear")
def clear():

    clear_history()

    return {

        "message": "Conversation history cleared"

    }