import os
import pymysql 

class SqlClient:
    def __init__(self):
        self.sql_host = os.getenv("DB_HOST")
        self.port = os.getenv("DB_PORT", 3306)
        self.password = os.getenv("DB_PASSWORD")
        self.user = os.getenv("DB_USER", "root")
        self.db = os.getenv("DB_DAMAGE_NAME", "Damage")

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
        CREATE TABLE IF NOT EXISTS Damage (
            timestamp VARCHAR(255),
            id_attack VARCHAR(255),
            id_entity VARCHAR(255),
            result VARCHAR(255)
            )''')
        cursor.close()
        conn.close()
    
    def insert_to_table(self, data):
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO Damage (
                timestamp, id_attack, id_entity, result)
            VALUES (%s,%s,%s,%s,%s,%s,%s)''',(
                data.get("timestamp"),
                data.get("id_attack"),
                data.get("id_entity"),
                data.get("result")))
        conn.commit()
        cursor.close()
        conn.close()