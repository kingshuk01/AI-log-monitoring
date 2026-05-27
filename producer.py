import time
import random
from confluent_kafka import Producer

producer = Producer({'bootstrap.servers': 'localhost:9092'})

logs = [
    "INFO User logged in",
    "INFO Payment completed",
    "WARNING CPU usage 85%",
    "WARNING Memory usage 90%",
    "ERROR Database connection timeout",
    "ERROR Redis connection failed",
    "ERROR Authentication service unavailable"
]

while True:
    log = random.choice(logs)
    producer.produce("logs", value=log)
    producer.flush()
    print("Sent:", log)
    time.sleep(3)
