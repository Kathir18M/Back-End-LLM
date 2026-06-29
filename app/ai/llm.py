from litellm.exceptions import (
    RateLimitError,
    AuthenticationError,
    APIError
)

from app.core.config import get_models
from app.ai.retry import retry_request

from app.ai.metrics import (
    start_timer,
    end_timer,
    generate_metrics
)

from app.ai.logger import save

from app.ai.memory import (
    add_message,
    get_history
)


def generate_response(query, mode):

    models = get_models(mode)

    if models is None:
        return {
            "error": "Mode must be fast or pro"
        }

    last_error = None

    for index, model in enumerate(models):

        try:

            start = start_timer()

            messages = [

                {
                    "role": "system",
                    "content": "You are a helpful assistant."
                }

            ]

            messages.extend(get_history())

            messages.append(

                {
                    "role": "user",
                    "content": query
                }

            )

            response = retry_request(

                model=model.model,

                messages=messages,

                temperature=0.4,

                max_tokens=250

            )

            latency = end_timer(start)

            metric = generate_metrics(

                response=response,

                latency=latency,

                query=query,

                provider=model.name,

                model=model.model,

                mode=mode,

                fallback=index != 0,

                status="success"

            )

            save(metric)

            output = response.choices[0].message.content

            add_message("user", query)
            add_message("assistant", output)

            return {

                "response": output,

                "metrics": metric

            }

        except (

            RateLimitError,
            AuthenticationError,
            APIError,
            Exception

        ) as e:

            last_error = e

            metric = generate_metrics(

                response=None,

                latency=0,

                query=query,

                provider=model.name,

                model=model.model,

                mode=mode,

                fallback=index != 0,

                status=type(e).__name__

            )

            save(metric)

            print(f"{model.name} failed. Trying fallback model...")

            continue

    return {

        "error": str(last_error)

    }


def stream_response(query, mode):

    models = get_models(mode)

    if models is None:

        yield "Mode must be fast or pro"

        return

    for model in models:

        try:

            messages = [

                {
                    "role": "system",
                    "content": "You are a helpful assistant."
                }

            ]

            messages.extend(get_history())

            messages.append(

                {
                    "role": "user",
                    "content": query
                }

            )

            response = retry_request(

                model=model.model,

                messages=messages,

                temperature=0.4,

                max_tokens=250,

                stream=True

            )

            full_response = ""

            for chunk in response:

                if (

                    chunk.choices and
                    chunk.choices[0].delta.content

                ):

                    text = chunk.choices[0].delta.content

                    full_response += text

                    yield text

            add_message("user", query)
            add_message("assistant", full_response)

            return

        except Exception:

            print(f"{model.name} failed. Trying fallback model...")

            continue

    yield "Unable to generate response."