class IntelManager:
    def __init__(self, consumer, validator, db_saver, producer):
        self.consumer, self.validator = consumer, validator
        self.db_saver, self.producer = db_saver, producer

    def process_one_message(self):
        message = self.consumer.consume()
        if message is None: return
        
        topic, data = message["topic"], message["data"]
          
        if topic == "Intel":
            is_valid, result = self.validator.validate(data)
            if is_valid: self.db_saver.save_intel(result)
            else: self.producer.send_to_dlq(data, result)
        elif topic == "Attack": self.db_saver.save_attack(data)
        elif topic == "Damage": self.db_saver.save_damage(data)