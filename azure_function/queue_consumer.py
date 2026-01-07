import pyodbc
import json
import os
import azure.functions as func

def main(msg: func.QueueMessage) -> None:
    # Decode the message body
    data = json.loads(msg.get_body().decode('utf-8'))

    # Directly hard-code the SQL connection string
    connection_string = os.getenv("AZURE_SQL_CONNECTION_STRING")


    # Set up the connection to Azure SQL Database
    conn = pyodbc.connect(connection_string)
    cursor = conn.cursor()

    # Insert data into the SensorData table
    cursor.execute(
        "INSERT INTO SensorData (timestamp, temperature, humidity, pressure) VALUES (?, ?, ?, ?)",
        data["timestamp"], data["temperature"], data["humidity"], data["pressure"]
    )
    conn.commit()
    cursor.close()
    conn.close()
