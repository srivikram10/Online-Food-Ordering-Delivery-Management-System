import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def init_db():
    try:
        conn = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', '')
        )
    except Exception as e:
        print("Failed to connect to MySQL. Ensure XAMPP/MySQL is running and credentials are correct.")
        print(f"Error: {e}")
        return

    cursor = conn.cursor()
    with open('schema.sql', 'r') as file:
        sql_file = file.read()
        
    sql_commands = sql_file.split(';')
    for command in sql_commands:
        if command.strip():
            try:
                cursor.execute(command)
                print(f"Executed: {command.strip()[:50]}...")
            except Exception as e:
                print(f"Command skipped/failed: {e}")
                
    conn.commit()
    cursor.close()
    conn.close()
    print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()
