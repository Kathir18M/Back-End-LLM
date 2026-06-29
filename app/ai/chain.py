from app.ai.retry import retry_request
from app.core.config import get_models


def chain_response(query, mode):

    models = get_models(mode)

    if models is None:
        return {
            "error": "Mode must be fast or pro"
        }

    model = models[0]   

    response1 = retry_request(

        model=model.model,

        messages=[
            {
                "role": "system",
                "content": "Explain the user's question in detail."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    output1 = response1.choices[0].message.content

    
    response2 = retry_request(

        model=model.model,

        messages=[
            {
                "role": "system",
                "content": "Summarize the following in 3 lines."
            },
            {
                "role": "user",
                "content": output1
            }
        ]
    )

    output2 = response2.choices[0].message.content

    return {
        "detailed_answer": output1,
        "summary": output2
    }