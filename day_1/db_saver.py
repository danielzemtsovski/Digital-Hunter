import pymysql
import os

class DatabaseSaver:
    def __init__(self):
        self.conn = pymysql.connect(
            host=os.getenv("DB_HOST", "db"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "my_password"),
            database=os.getenv("DB_NAME", "intel_db")
        )
        self.cursor = self.conn.cursor()

    def save_intel(self, data):
        self._save_to_sigint(data)

    def save_attack(self, data):
        query = "INSERT INTO attacks (timestamp, target_id) VALUES (%s, %s)"
        self.cursor.execute(query, (data['timestamp'], data['target_id']))
        self.conn.commit()

    def save_damage(self, data):
        query = "INSERT INTO damage (timestamp, severity) VALUES (%s, %s)"
        self.cursor.execute(query, (data['timestamp'], data['severity']))
        self.conn.commit()

    def _save_to_sigint(self, data):
        query = """INSERT INTO sigint_data (signal_id, entity_id, reported_lat, reported_lon) 
                   VALUES (%s, %s, %s, %s)"""
        try:
            self.cursor.execute(query, (data['signal_id'], data['entity_id'], 
                                        data['reported_lat'], data['reported_lon']))
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(f"Database error: {e}")

    def finalize(self):
        self.cursor.close()
        self.conn.close()