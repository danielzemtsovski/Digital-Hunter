import os
import pymysql 

class SqlClient:
    def __init__(self):
        self.sql_host = os.getenv("DB_HOST")
        self.port = os.getenv("DB_PORT", 3306)
        self.password = os.getenv("DB_PASSWORD")
        self.user = os.getenv("DB_USER", "root")
        self.db = os.getenv("DB_INTEL_NAME", "Intel")


    def get_connection(self):
        return pymysql.connect(
                host=self.sql_host,
                user=self.user, 
                password=self.password,    
                database=self.db) 


    def use_tables(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.db}")
        cursor.execute(f"USE {self.db}")

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Intel (
            timestamp VARCHAR(255),
            signal_id VARCHAR(255),
            entity_id VARCHAR(255),
            reported_lat VARCHAR(255),
            reported_lonphone VARCHAR(255),
            signal_type VARCHAR(255),
            priority_level INT
            )''')
        cursor.close()
        conn.close()
    
    def insert_to_table(self, data):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO Intel (
                timestamp, signal_id, entity_id, reported_lat,
                       reported_lonphone, signal_type, priority_level)
            VALUES (%s,%s,%s,%s,%s,%s,%s)''',(
                data.get("timestamp"),
                data.get("signal_id"),
                data.get("entity_id"),
                data.get("reported_lat"),
                data.get("reported_lonphone"),
                data.get("signal_type"),
                data.get("priority_level")))
     
        conn.commit()
        cursor.close()
        conn.close()

    def get_Haversine(self, entity_id):
        conn = self.get_connection()
        cursor = conn.cursor()
        query = "SELECT reported_lat, reported_lonphone, timestamp FROM Intel WHERE entity_id = 'SOME_ID' order by timestamp desc"
        cursor.execute(query, (entity_id))
        result = 
