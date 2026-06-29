import time
from datetime import datetime


def start_timer():
    return time.time()


def end_timer(start):
    return round(time.time()-start,3)


def generate_metrics(response,
                     latency,
                     query,
                     provider,
                     model,
                     mode,
                     fallback,
                     status):

    if response:

        prompt=response.usage.prompt_tokens
        completion=response.usage.completion_tokens
        total=response.usage.total_tokens

    else:

        prompt=0
        completion=0
        total=0

    return {

        "timestamp":datetime.now().isoformat(),

        "query":query,

        "mode":mode,

        "provider":provider,

        "model":model,

        "fallback_used":fallback,

        "latency_sec":latency,

        "prompt_tokens":prompt,

        "completion_tokens":completion,

        "total_tokens":total,

        "status":status

    }