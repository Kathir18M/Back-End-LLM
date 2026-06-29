from litellm import completion

PRIMARY_MODEL = "groq/llama-3.3-70b-versatile"
FALLBACK_MODEL = "gemini/gemini-2.5-flash"

def get_completion():
    start_time = time.time()

    try:
        response = completion(
            model=PRIMARY_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "Answer the user's question"
                },
                {
                    "role": "user",
                    "content": "How AI works"
                }
            ]
        )

        print("Primary model used")
        print(response.choices[0].message.content)

    except Exception as e:
        print("Primary failed:", e)

        try:
            response = completion(
                model=FALLBACK_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "Answer the user's question"
                    },
                    {
                        "role": "user",
                        "content": "How AI works"
                    }
                ]
            )

            print("Fallback model used")
            print(response.choices[0].message.content)

        except Exception as e:
            print("Fallback also failed:", e)

get_completion()