from kafka_consumer import KafkaConsumer
from validator import Validator
from sql_client import SqlClient
from kafka_produser import KafkaPublisher
from logger import log_event


class Main:
    def __init__(self):
        self.validator=Validator()
        self.kafka_produser=KafkaPublisher()
        self.kafka_consumer=KafkaConsumer()
        self.sql_client=SqlClient()
        try:
            self.sql_client.use_tables()
            log_event.info("Database loaded successfully")
        except Exception as e:
            log_event.error("Database error: {e}")
   
    def process_task(self, data):
        is_valid, error = self.validator.validate(data)
        if is_valid:
            try:
                self.sql_client.insert_to_table(data[data])
                log_event.info("Database sending to sql successfully")
            except Exception as e:
                log_event.error("Database error: {e}")
        else:
            log_event.info("Problematic data, which Kafka would have liked")
            self.kafka_produser.send_to_dlq(data, str(error))

if __name__ == "__main__":
    app = Main()
    app.run()
