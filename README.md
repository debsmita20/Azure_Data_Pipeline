# Azure Data Pipeline Project

## Overview
This project demonstrates an end-to-end Azure-based data pipeline that simulates sensor data, ingests it using a queue-based architecture, and stores it in an Azure SQL Database.

The pipeline is designed to showcase core data engineering concepts such as data generation, message queuing, serverless processing, and database ingestion using Azure services.

## Pipeline Architecture
 Data Flow:

- A Python script generates sensor data (temperature, humidity, pressure) in JSON format.
- The data is sent to an Azure Storage Queue (simulated producer).
- An Azure Function with a Queue Trigger consumes the messages.
- The Azure Function inserts the data into an Azure SQL Database.
- Data ingestion is verified using a SQL query script.

## Pipeline Architecture

The pipeline workflow is illustrated in the presentation below:
[View Presentation](screenshots/Azure_Data_Pipeline_Presentation.pptx)

## Technologies Used
- Python
- Azure Functions
- Azure Storage Queue
- Azure SQL Database
- JSON

## Key Features
- Simulated real-time sensor data generation
- Queue-based asynchronous ingestion
- Serverless data processing using Azure Functions
- Secure database connectivity using environment variables
- Modular and readable project structure

## Security Note
Sensitive information such as database credentials is not hard-coded in the repository.
All secrets are stored securely using environment variables (.env file locally and Application Settings in Azure).

## Learning Outcomes
- Understanding of queue-based data pipelines
- Hands-on experience with Azure serverless services
- Secure handling of database connections
- End-to-end data ingestion workflow design

## Author
Debsmita Das
Data Engineer | Azure | SQL | Python | Databricks | Delta Lake



