import json
import sqlite3
import requests
from confluent_kafka import Consumer

OLLAMA_URL = "http://localhost:11434/api/generate"

consumer = Consumer({
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'ai-monitor',
    'auto.offset.reset': 'earliest'
})

consumer.subscribe(['logs'])

def analyze(log):
    prompt = f'''
Analyze the log and return JSON.

Log:
{log}

Format:
{{
  "severity":"",
  "root_cause":"",
  "recommendation":""
}}
'''
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False,
            "format": "json"
        }
    )
    return response.json()["response"]

while True:
    msg = consumer.poll(1)

    if msg is None:
        continue

    log = msg.value().decode()
    print("Received:", log)

    if "ERROR" not in log:
        continue

    try:
        data = json.loads(analyze(log))

        conn = sqlite3.connect("alerts.db")
        conn.execute(
            '''
            INSERT INTO alerts
            (log,severity,root_cause,recommendation)
            VALUES (?,?,?,?)
            ''',
            (
                log,
                data["severity"],
                data["root_cause"],
                data["recommendation"]
            )
        )
        conn.commit()
        conn.close()

    except Exception as e:
        print("Error:", e)
