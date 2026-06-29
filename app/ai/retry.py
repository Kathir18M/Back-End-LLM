import time

from litellm import completion
from litellm.exceptions import (
    RateLimitError,
    APIError,
    ServiceUnavailableError
)

from app.core.config import (
    MAX_RETRIES,
    RETRY_DELAY
)


def retry_request(
    model,
    messages,
    temperature=0.4,
    max_tokens=250,
    stream=False
):

    for attempt in range(MAX_RETRIES):

        try:

            response = completion(
    model=model,
    messages=messages,
    temperature=temperature,
    max_tokens=max_tokens,
    stream=stream
    )
    

            return response

        except (
            RateLimitError,
            APIError,
            ServiceUnavailableError
        ):

            print(f"Retry {attempt + 1}/{MAX_RETRIES}")

            if attempt < MAX_RETRIES - 1:

                time.sleep(RETRY_DELAY)

            else:

                raise