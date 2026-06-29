from dotenv import load_dotenv
import os

load_dotenv()


class ModelConfig:

    def __init__(self, name, model):
        self.name = name
        self.model = model


FAST_MODELS = [
    ModelConfig("Gemini", "gemini/gemini-2.5-flash"),
    ModelConfig("Groq", "groq/llama-3.3-70b-versatile")
]

PRO_MODELS = [
    ModelConfig("Groq", "groq/llama-3.3-70b-versatile"),
    ModelConfig("Gemini", "gemini/gemini-2.5-flash")
]


def get_models(mode):

    if mode.lower() == "fast":
        return FAST_MODELS

    elif mode.lower() == "pro":
        return PRO_MODELS

    return None

MAX_RETRIES = 3
RETRY_DELAY = 2