import json
import random
from datetime import datetime

# Function to generate temperature, humidity, and pressure data
def generate_data():
    data = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "temperature": round(random.uniform(-10, 40), 2),  # Temperature in Celsius
        "humidity": round(random.uniform(20, 100), 2),     # Humidity percentage
        "pressure": round(random.uniform(980, 1050), 2)    # Pressure in hPa
    }
    return json.dumps(data)

# Main function to generate and print data
if __name__ == "__main__":
    for _ in range(5):  # Generate 5 samples
        data_sample = generate_data()
        print(f"Generated Data: {data_sample}")
