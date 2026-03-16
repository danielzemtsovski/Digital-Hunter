import os
import pymysql 

class SqlClient:
    def __init__(self):
        self.sql_host = os.getenv("DB_HOST")
        self.port = os.getenv("DB_PORT", 3306)
        self.password = os.getenv("DB_PASSWORD")
        self.user = os.getenv("DB_USER", "root")
        self.db = os.getenv("DB_ATTACK_NAME", "Attack")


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
        CREATE TABLE IF NOT EXISTS Attack (
            timestamp VARCHAR(255),
            attack_id VARCHAR(255),
            entity_id VARCHAR(255),
            weapon_type VARCHAR(255)
            )''')
        cursor.close()
        conn.close()
    
    def insert_to_table(self, data):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO Attack (
                timestamp, attack_id, entity_id, weapon_type)
            VALUES (%s,%s,%s,%s,%s,%s,%s)''',(
                data.get("timestamp"),
                data.get("attack_id"),
                data.get("entity_id"),
                data.get("weapon_type")
                ))
     
        conn.commit()
        cursor.close()
        conn.close()