# AI Log Monitoring System

Run:

1. docker compose up -d
2. pip install -r requirements.txt
3. python database.py
4. ollama pull llama3
5. python producer.py
6. python analyzer.py
7. uvicorn dashboard:app --reload

Dashboard:
http://localhost:8000/docs
