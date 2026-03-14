# Server Log Analyzer
# This program reads server logs and performs analysis such as:
# counting log levels, finding the most recent log, and filtering logs by date.

def read_logs():

    logs = []

    try:
        with open("logs.txt", "r") as file:

            for line in file:

                parts = line.strip().split(" ", 3)

                # Handle malformed logs
                if len(parts) < 4:
                    print("Warning: Skipping invalid log:", line.strip())
                    continue

                timestamp = parts[0] + " " + parts[1]
                level = parts[2]
                message = parts[3]

                log_entry = {
                    "timestamp": timestamp,
                    "level": level,
                    "message": message,
                    "raw": line.strip()
                }

                logs.append(log_entry)

    except FileNotFoundError:
        print("Error: logs.txt file not found")
        return []

    return logs


def count_log_levels(logs):

    counts = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "DEBUG": 0
    }

    for log in logs:

        level = log["level"]

        if level in counts:
            counts[level] += 1

    print("\nLog Level Counts:")

    for level, count in counts.items():
        print(level + ":", count)


def find_most_recent(logs, level):

    recent_log = None

    for log in logs:

        if log["level"] == level:

            if recent_log is None:
                recent_log = log

            elif log["timestamp"] > recent_log["timestamp"]:
                recent_log = log

    if recent_log:
        print("\nMost Recent", level, "Entry:")
        print(recent_log["raw"])
    else:
        print("No log found for this level")


def filter_logs_by_date(logs, start_date, end_date):

    filtered = []

    for log in logs:

        log_date = log["timestamp"].split(" ")[0]

        if start_date <= log_date <= end_date:
            filtered.append(log["raw"])

    if not filtered:
        print("No logs found in given date range")
        return

    with open("filtered_logs.txt", "w") as file:

        for line in filtered:
            file.write(line + "\n")

    print("\nFiltered logs saved to filtered_logs.txt")


def main():

    print("Server Log Analyzer Started")

    logs = read_logs()

    # Handle empty log file
    if not logs:
        print("No logs available")
        return

    # Requirement 2: Count log levels
    count_log_levels(logs)

    # Requirement 3: Find most recent log entry
    valid_levels = ["INFO", "WARNING", "ERROR", "DEBUG"]

    level = input("\nEnter log level: ").strip().upper()

    if level not in valid_levels:
        print("Invalid log level")
    else:
        find_most_recent(logs, level)

    # Requirement 4: Filter logs by date
    start = input("\nEnter start date (YYYY-MM-DD): ").strip()
    end = input("Enter end date (YYYY-MM-DD): ").strip()

    if len(start) != 10 or len(end) != 10:
        print("Invalid date format")
        return

    filter_logs_by_date(logs, start, end)


if __name__ == "__main__":
    main()