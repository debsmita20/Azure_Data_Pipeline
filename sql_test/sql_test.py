import pyodbc
import os

# Read SQL connection string from environment variable
connection_string = os.getenv("AZURE_SQL_CONNECTION_STRING")

# Establish a connection
conn = pyodbc.connect(connection_string)
cursor = conn.cursor()

# Fetch recent records to verify ingestion
cursor.execute(
    "SELECT TOP 5 timestamp, temperature, humidity, pressure FROM SensorData ORDER BY timestamp DESC"
)

for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
