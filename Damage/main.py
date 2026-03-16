from kafka_consumer import KafkaConsumer
from sql_client import SqlClient
from logger import log_event

class Main:
    def __init__(self):
        self.kafka_consumer=KafkaConsumer()
        self.sql_client=SqlClient()
        try:
            self.sql_client.use_tables()
            log_event.info("Database loaded successfully")
        except Exception as e:
            log_event.error("Database error: {e}")


    def Run(self):
        log_event.info("servis started")
        while True:
            data = self.kafka_consumer.consume()
            if data is not None:
                self.process_task(data)
                log_event.info("No data found")

    def process_task(self, data):
        self.sql_client.insert_to_table(data[data])  
        log_event.info("The data was successfully saved to the database.")


if __name__ == "__main__":
    app = Main()
    app.run()
