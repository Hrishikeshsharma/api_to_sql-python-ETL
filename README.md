# Electrical Engineering Job Data Pipeline

**Python | REST API | Pandas | FastAPI | SQLAlchemy | SQL**

## Project Overview

This project implements an ETL (Extract, Transform, Load) pipeline to collect and process electrical engineering job listings from Apna Jobs.
The application retrieves job data using Python Requests, processes JSON responses, extracts relevant fields, cleans and transforms the data using Pandas, and exposes the processed dataset through FastAPI.
The next development phase involves integrating SQLAlchemy to store the transformed data in a relational database.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | Fetch data from an API |
| JSON | Process API responses |
| Pandas | Data extraction, cleaning, and transformation |
| FastAPI | Expose processed data through REST endpoints |
| SQLAlchemy | Database integration (Planned) |
| SQL Database | Store cleaned job records (Planned) |

## ETL Workflow

### 1. Data Extraction
- Fetch electrical engineering job listings from an API.
- Send HTTP requests using Python Requests.
- Retrieve and parse JSON responses.
- Handle API response status codes.

### 2. Data Transformation
- Extract useful fields from the JSON response.
- Convert extracted records into a Pandas DataFrame.
- Handle missing and null values.
- Remove duplicate records.
- Standardize column names and data formats.
- Prepare structured data for further processing.

### 3. Data Export Using FastAPI
- Develop REST API endpoints using FastAPI.
- Convert cleaned DataFrame records into JSON.
- Return processed job data through API responses.
- Allow other applications to consume the transformed dataset.

### 4. Database Integration (Planned)
- Establish database connectivity using SQLAlchemy.
- Define database tables and models.
- Load cleaned job records into a relational database.
- Implement duplicate-handling logic.
- Validate successful data insertion.

## Data Fields

The pipeline is designed to extract relevant job information, such as:

- Job Title
- Company Name
- Job Location
- Salary
- Experience Required
- Job Description
- Job Posting Date
- Job URL

Actual fields depend on the data returned by the source API.

## Project Status

| Module | Status |
|---|---|
| API Data Extraction | Completed |
| JSON Parsing | Completed |
| Data Extraction Using Pandas | Completed |
| Data Cleaning and Transformation | Completed |
| FastAPI Integration | Completed |
| SQLAlchemy Integration | Planned |
| Database Loading | Planned |

## Learning Outcomes

Through this project, I gained hands-on experience in:

- Consuming REST APIs using Python.
- Processing JSON data.
- Transforming raw data into structured Pandas DataFrames.
- Implementing data-cleaning operations.
- Developing REST endpoints using FastAPI.
- Understanding the architecture of an ETL pipeline.

## Future Enhancements

- Integrate SQLAlchemy with a relational database.
- Implement incremental data loading.
- Add logging and exception handling.
- Automate pipeline execution.
- Implement data-quality validation.

## Conclusion

This project demonstrates a practical Python-based data engineering workflow covering API integration, JSON processing, data transformation, and REST API development.
The final goal is to build a complete API-to-Database ETL pipeline using SQLAlchemy for persistent data storage.
