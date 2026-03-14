# Server Log Analyzer

## Overview

This project is a simple Python program that analyzes server log files.
It reads logs from a text file, extracts useful information, and allows the user to perform basic log analysis operations.

The program helps:

* Count occurrences of different log levels
* Find the most recent log entry for a specific log level
* Filter logs within a given date range

---

## Log Format

Each log entry in `logs.txt` must follow this format:

YYYY-MM-DD HH:MM:SS LOG_LEVEL Message

Example:

2025-01-10 09:23:45 INFO Application started
2025-01-10 09:25:00 WARNING Disk space low
2025-01-10 09:26:30 ERROR Unable to connect to database

Where:

* **Timestamp** → Date and time of the log entry
* **Log Level** → INFO, WARNING, ERROR, or DEBUG
* **Message** → Description of the event

---

## Features

### 1. Read and Parse Logs

The program reads log entries from `logs.txt` and extracts:

* timestamp
* log level
* message

Invalid or malformed log entries are skipped with a warning message.

### 2. Count Log Levels

Displays the number of occurrences for each log level.

Example output:

INFO: 2
WARNING: 2
ERROR: 2
DEBUG: 1

### 3. Find Most Recent Log Entry

The user can enter a log level (INFO, WARNING, ERROR, DEBUG), and the program will display the most recent log entry for that level.

### 4. Filter Logs by Date Range

The user can enter:

* Start date
* End date

All logs within the date range are extracted and saved to:

filtered_logs.txt

---

## How to Run the Program

1. Make sure Python 3 is installed.
2. Place `log_analyzer.py` and `logs.txt` in the same directory.
3. Open a terminal in that directory.
4. Run the program:

python log_analyzer.py

---

## Example Execution

User input:

Log level: ERROR
Start date: 2025-01-10
End date: 2025-01-10

Program output:

Log Level Counts:
INFO: 2
WARNING: 2
ERROR: 2
DEBUG: 1

Most Recent ERROR Entry:
2025-01-10 09:35:20 ERROR Timeout occurred

Filtered logs saved to filtered_logs.txt

---

## Files in the Project

log_analyzer.py → Main Python program
logs.txt → Sample log file
filtered_logs.txt → Output file containing filtered logs
README.md → Project documentation

---

## Assumptions

* Log entries follow the format: `YYYY-MM-DD HH:MM:SS LEVEL Message`
* Log levels are one of: INFO, WARNING, ERROR, DEBUG
* Invalid or malformed log lines are skipped
* Date filtering uses the format `YYYY-MM-DD`

---

## Error Handling

The program handles several edge cases:

* Missing `logs.txt` file
* Empty log files
* Invalid log levels
* Malformed log entries
* Date ranges where no logs are found

---

## Sample Log File (logs.txt)

2025-01-10 09:23:45 INFO Application started
2025-01-10 09:25:00 WARNING Disk space low
2025-01-10 09:26:30 ERROR Unable to connect to database
2025-01-10 09:30:15 INFO User logged in
2025-01-10 09:35:20 ERROR Timeout occurred
2025-01-10 09:40:05 WARNING CPU usage high
2025-01-11 10:15:45 DEBUG Debugging started

---

## Possible Improvements

* Add automated unit tests using pytest
* Support filtering by log level and date together
* Provide a command-line argument interface


