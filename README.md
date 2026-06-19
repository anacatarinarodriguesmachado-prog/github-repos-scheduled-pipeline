# GitHub Repositories Scheduled Pipeline

This project automates a Python data pipeline that extracts data from the GitHub API, transforms it with pandas, saves the result as a CSV file, and schedules recurring executions using the `schedule` library.

## Project Objective

The goal of this project is to practice data pipeline automation concepts using Python.

The pipeline:

- Extracts data from the GitHub REST API
- Retrieves the most starred Python repositories
- Transforms the JSON response into a pandas DataFrame
- Saves the final dataset as a CSV file
- Runs automatically on a daily schedule
- Records execution events and errors in a log file

## Technologies Used

- Python
- Requests
- Pandas
- Schedule
- Logging
- GitHub REST API
- CSV

## Project Structure

```text
github-repos-scheduled-pipeline/
│
├── data/
│   └── github_python_repos.csv
│
├── logs/
│   └── pipeline.log
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
│
├── scheduler.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Pipeline Steps
### 1. Extract
Implemented in src/extract.py.
This step sends a request to the GitHub API and retrieves repository data in JSON format.
### 2. Transform
Implemented in src/transform.py.
This step selects relevant fields from the API response and converts the data into a pandas DataFrame.
### 3. Load
Implemented in src/load.py.
This step saves the transformed DataFrame as a CSV file in the data/ folder.
### 4. Schedule
Implemented in scheduler.py.
This step schedules the pipeline to run every day at 09:00.
The scheduler uses a loop to check for pending tasks and logs each execution.

## Logs
Execution logs are saved at: logs/pipeline.log
The log records:
when the pipeline starts
when it finishes successfully
when it fails and why

### Skills Demonstrated
This project demonstrates the following Data Analyst skills:
- API data extraction
- JSON data handling
- Data transformation with pandas
- CSV export
- Python scheduling
- Logging
- Error handling with try/except
- Data pipeline automation
- Modular Python project structure
- Git and GitHub version control
- Technical documentation