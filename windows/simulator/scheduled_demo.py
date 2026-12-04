
from pathlib import Path
from datetime import datetime, timezone
import json
import os
import sys
import uuid

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent

LOGS_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOGS_DIR / "scheduled_demo.jsonl"

TASK_NAME = "BusinessLab-Status-Demo"


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def create_status_record():
    return {
        "schema_version": 1,
        "run_id": str(uuid.uuid4()),
        "task_name": TASK_NAME,
        "module": "scheduled_demo",
        "state": "completed",
        "timestamp_utc": utc_now(),
        "process_id": os.getpid(),
        "python_executable": sys.executable,
        "working_directory": str(Path.cwd()),
        "summary": "Harmless scheduled lab status check."
    }


def save_status_record(record):
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


def main():
    print()
    print("=== M6 Scheduled Execution Demo ===")
    print()

    record = create_status_record()

    try:
        save_status_record(record)

        print("Status: Completed")
        print(f"Task: {record['task_name']}")
        print(f"Run ID: {record['run_id']}")
        print(f"Executed UTC: {record['timestamp_utc']}")
        print(f"Python: {record['python_executable']}")
        print(f"Working directory: {record['working_directory']}")
        print()
        print("Log saved to:")
        print(LOG_FILE)
        print()
        print("No business or exercise files were changed.")

    except OSError as error:
        print(f"Error writing status log: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
