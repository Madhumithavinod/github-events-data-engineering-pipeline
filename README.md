# GitHub Events Data Engineering Pipeline

## Project Overview
An end-to-end Python-based ETL (Extract, Transform, Load) pipeline that collects real-time public GitHub events using the GitHub REST API, processes and cleans the data, and stores it in an SQLite database.

## Tech Stack
- Python 3
- GitHub REST API
- Pandas
- Requests
- SQLite
- JSON
- Logging

## Project Architecture

GitHub REST API  
↓  
Data Extraction (JSON)  
↓  
Raw Data Storage  
↓  
Data Transformation & Cleaning  
↓  
Processed CSV Storage  
↓  
Incremental Database Loading  
↓  
SQLite Database  
↓  
SQL Analytics

## Key Features
- Automated extraction of public GitHub events.
- JSON-based raw data storage.
- Data cleaning and duplicate removal.
- Timestamp standardization using Pandas.
- Incremental database loading using SQLite.
- Duplicate prevention using primary keys.
- Pipeline execution monitoring through logging.
- SQL-based repository and event analytics.

## Project Structure

```text
01-github-events-pipeline/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── github_events.db
│
├── logs/
│   └── pipeline.log
│
├── src/
│
├── fetch_github_events.py
├── transform_github_events.py
├── load_to_database.py
├── analytics.py
├── logger_config.py
├── test_logger.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd 01-github-events-pipeline
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Pipeline

```bash
python main.py
```

## Database

The project uses SQLite to store structured GitHub event records.

The database supports incremental loading and prevents duplicate event IDs.

## Analytics

SQL-based analytics are performed to identify:
- Most active GitHub repositories.
- Popular event types.
- Repository activity patterns.
- User contribution activity.

## Results

The pipeline successfully completed an end-to-end ETL execution, processing multiple batches of GitHub events and storing 90 unique records in the SQLite database during the demonstrated run.

## Future Enhancements
- Schedule automated pipeline execution.
- Build an interactive Power BI dashboard.
- Integrate cloud storage.
- Deploy the pipeline using a cloud platform.

---
**Developed as a Data Engineering Portfolio Project.**