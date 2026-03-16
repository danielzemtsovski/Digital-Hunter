from confluent_kafka import Consumer
import json
import os
from logger import log_event


kafka_uri = os.getenv("KAFKA_URI", "localhost:9092") 
kafka_topic= os.getenv("KAFKA_TOPICS", ['Intel', 'Attack', 'Damage'])

class KafkaConsumer:
    def __init__(self):
        self.consumer = Consumer({
            'bootstrap.servers': kafka_uri,
            'group.id': 'metadata_consumer_group',
            'auto.offset.reset': 'earliest'})
        
        self.consumer.subscribe(kafka_topic)

    def consume(self):
        msg = self.consumer.poll(1.0)
        if msg is None:
            return None
        if msg.error():
            log_event.error(f"Kafka Consumer error: {msg.error()}")
            return None
        try:
            value = msg.value().decode("utf-8")
            return {
                "topic": msg.topic(),
                "data": json.loads(value)}
        except Exception as e:
            log_event.error(f"JSON Decode Error: {type(e).__name__} - {str(e)}")
            return None

