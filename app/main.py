from fastapi import FastAPI

from app.routes.llm import router

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "LLM Backend Running"
    }


@app.get("/health")
def health():

    return {
        "status": "ok"
    }


app.include_router(router)

