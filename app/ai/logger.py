import json
import csv
import os

os.makedirs("logs",exist_ok=True)

JSON_FILE="logs/metrics.json"
CSV_FILE="logs/metrics.csv"


def save(metric):

    # JSON

    if os.path.exists(JSON_FILE):

        with open(JSON_FILE,"r") as f:
            data=json.load(f)

    else:

        data=[]

    data.append(metric)

    with open(JSON_FILE,"w") as f:
        json.dump(data,f,indent=4)

    # CSV

    file_exists=os.path.exists(CSV_FILE)

    with open(CSV_FILE,"a",newline="") as f:

        writer=csv.DictWriter(
            f,
            fieldnames=list(metric.keys())
        )

        if not file_exists:

            writer.writeheader()

        writer.writerow(metric)     