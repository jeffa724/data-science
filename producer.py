import time
import json
from kafka import KafkaProducer
from faker import Faker
 
fake = Faker()
 
def fake_user():
    return{
        "name": fake.name(),
        "address": fake.address(),
        "email": fake.email()
    }
 
producer = KafkaProducer(bootstrap_servers='localhost:9092', value_serializer=lambda v: json.dumps(v).encode('utf-8'))
while True:
    user=fake_user()
    producer.send('exams', user)
    print(f"sent: {user}")
    time.sleep(20)