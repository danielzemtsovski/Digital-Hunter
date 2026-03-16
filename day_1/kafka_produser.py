from confluent_kafka import Producer
import json
import os
from logger import log_event


class KafkaPublisher:
    def __init__(self):
        self.servers = os.getenv("KAFKA_URI", "kafka:9092")
        self.producer = Producer({'bootstrap.servers': self.servers})

    def delivery_report(self, err, msg):
        if err is not None:
            log_event.error(f"Delivery failed: {err}")
        else:
            log_event.info(f"Delivered {msg.value().decode('utf-8')}")
            log_event.info(f"Delivered to {msg.topic()} : partition {msg.partition()} : at offset {msg.offset()}")
           
    def publish_raw(self, data, topic):
        try:
            self.producer.produce(
                topic=topic, 
                value=json.dumps(data).encode('utf-8'),
                on_delivery=self.delivery_report)
            self.producer.poll(0)
        except Exception as e:
            log_event.error(f"Error publish to Kafka: {type(e).__name__} - {str(e)}")


    def send_to_dlq(self, data, error_msg):
        dql_topic = os.getenv("DLQ_TOPIC", "intel_signals_dql")
        self.publish_raw({"data": data, "error": error_msg}, dql_topic)


    def finalize(self):
        self.producer.flush()
        log_event.info("Kafka finish sending")