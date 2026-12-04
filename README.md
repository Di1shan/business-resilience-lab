# Business Resilience Lab

A personal cybersecurity project focused on understanding malware-like behaviour, business disruption, detection, and recovery in a controlled and isolated lab environment.

## Project Overview

This project uses two virtual machines running in VMware Fusion:

- **Windows 11 ARM64** – fictional business application and controlled behaviour simulator
- **Kali Linux ARM64** – event receiver, network monitoring, and traffic analysis

The project simulates controlled changes to disposable business data and examines how those changes can be detected, contained, and recovered from.

No live malware is used. Controlled file changes are manually started and restricted to generated lab data. M6 schedules a separate status-only script.

## Project Goals

- Build a fictional business application using Python
- Create synthetic customer and invoice data
- Develop a controlled behaviour simulator
- Monitor file and network activity
- Build an integrity monitoring system
- Test defensive controls
- Implement backup and recovery procedures
- Measure disruption, detection, and recovery
- Document results and evidence

## Repository Structure

```text
business-resilience-lab/
├── windows/
│   ├── business_app.py
│   ├── setup_business.py
│   ├── business-data/
│   ├── exercise-data/
│   ├── simulator/
│   │   ├── main.py
│   │   ├── config.json
│   │   ├── discovery.py
│   │   ├── file_behaviour.py
│   │   ├── sender.py
│   │   └── scheduled_demo.py
│   ├── monitoring/
│   ├── recovery/
│   ├── reports/
│   │   ├── m4_inventory.json
│   │   ├── m4_change_report.json
│   │   └── m4_undo_record.json
│   └── tests/
├── kali-server/
│   └── server.py
├── tests/
│   └── synthetic-fixtures/
├── docs/
│   ├── setup/
│   └── scenarios/
├── evidence/
│   └── sanitised/
│       ├── m0/
│       ├── m1/
│       ├── m2/
│       ├── m3/
│       ├── m4/
│       ├── m5/
│       ├── m6/
│       │   ├── sample-scheduled-log.jsonl
│       │   └── m6-task-deletion-verification.png
│       └── m7/
└── README.md
```

## Current Status

### Milestone M0 – Environment Setup

Completed the initial isolated lab environment using VMware Fusion on macOS.

- Windows 11 ARM64 VM configured with Python
- Kali Linux ARM64 VM configured with Python and Wireshark
- Both VMs connected through a private VMware network
- Windows-to-Kali communication successfully tested
- External network isolation verified
- Clean VMware recovery snapshot created for the project
- Lab environment ready for development and testing

**Status:** Completed

### Milestone M1 – Fictional Business Dataset

Created the initial fictional business dataset on the Windows lab VM.

- Created the required project folder structure
- Built `setup_business.py` using `pathlib` and `csv`
- Generated fictional customer data
- Generated fictional invoice data
- Created the daily operations document with a `LAB DATA ONLY` label
- Verified invoice total: `855.50`
- Verified unpaid total: `375.50`
- Verified that rerunning the setup script does not overwrite existing files

**Status:** Completed

### Milestone M2 – Business Application

Built the fictional business management application on the Windows lab VM.

- Added a command-line menu
- Added customer listing
- Added invoice listing
- Added unpaid invoice total calculation using `Decimal`
- Added invoice payment updates
- Added temporary-file replacement and backup handling
- Added daily report generation
- Added basic CSV validation and readable error handling
- Verified invoice updates persist after restarting the application
- Restored the dataset to the original baseline after testing

**Status:** Completed

### Milestone M3 – Simulator Controls and Safety Boundaries

Built the controlled behaviour simulator and added safety and scope validation before introducing any disruptive file behaviour.

- Created a separate disposable `exercise-data` copy of the business dataset
- Added a manifest containing the allowed synthetic files
- Added a required lab marker
- Added simulator configuration using `config.json`
- Added a command-line simulator menu
- Added dry-run mode
- Added unique run IDs
- Added per-run JSON records
- Added simulator state logging
- Added maximum file-count validation
- Added maximum total-size validation
- Added maximum run-duration configuration
- Added path validation to prevent operations outside the exercise directory
- Added protection against path traversal and unsafe junction targets
- Added a harmless marker-file simulation module
- Added a safety countdown before file creation
- Added manual cancellation during the countdown
- Added cleanup restricted to files created by the current run
- Added protection against repeated cleanup
- Verified normal `business-data` remains unchanged

Boundary tests completed:

- Missing lab marker
- Exercise root outside the project
- Excessive file count
- Junction pointing outside the allowed exercise directory
- Repeated cleanup
- Cancellation before file creation

Sanitised screenshots and example run records are stored under:

```text
evidence/sanitised/m3/
```

**Status:** Completed

### Milestone M4 – Scoped File Discovery and Controlled File Behaviour

Completed scoped file discovery and reversible file-behaviour testing using only the disposable `exercise-data` dataset.

#### Scoped file discovery

Created `discovery.py` to:

- Read the allowed files from `manifest.json`
- Check only manifested exercise files
- Record each file's relative path, extension, and size
- Identify missing manifested files
- Identify unexpected CSV or TXT files
- Create a structured inventory report
- Keep absolute user paths out of the public report

Generated report:

```text
windows/reports/m4_inventory.json
```

The final clean discovery run confirmed that the expected manifested files were present and no unexpected exercise files were found.

#### Controlled file behaviour

Created `file_behaviour.py` to perform a small set of controlled and reversible changes inside `exercise-data`.

The test module:

- Created a harmless M4 marker file
- Modified one synthetic text file
- Temporarily renamed the disposable `invoices.csv`
- Calculated SHA-256 hashes before and after controlled changes
- Recorded the exact operations in a change report
- Created an undo record before performing the changes
- Restored the renamed invoice file
- Restored the original text-file contents
- Removed the M4 marker
- Verified restored files using their original SHA-256 hashes

Generated records:

```text
windows/reports/m4_change_report.json
windows/reports/m4_undo_record.json
```

Recovery verification confirmed:

- Text file hash restored successfully
- Invoice file hash restored successfully
- Temporary renamed file removed
- M4 marker removed
- Original `invoices.csv` restored

#### Business application exercise mode

Updated `business_app.py` with a separate exercise mode.

Normal mode:

```powershell
python business_app.py
```

uses:

```text
business-data/
```

Exercise mode:

```powershell
python business_app.py --exercise
```

uses:

```text
exercise-data/
```

This allowed the controlled file-behaviour test to demonstrate a predictable business interruption without modifying the normal business dataset.

During the M4 test:

- The exercise application worked normally before the controlled change
- The disposable `invoices.csv` was temporarily unavailable
- The application displayed a clear missing-file error
- The controlled changes were undone
- The exercise application worked normally again after recovery
- The normal `business-data` dataset continued to work unchanged

Sanitised evidence is stored under:

```text
evidence/sanitised/m4/
```

**Status:** Completed

### Milestone M5 – Kali Receiver and Windows-to-Kali JSON Communication

Completed structured event communication between the Windows simulator environment and the Kali VM.

#### Kali event receiver

Created:

```text
kali-server/server.py
```

The receiver:

- Listens on TCP port `8001`
- Accepts `POST /events`
- Validates incoming JSON
- Requires a fixed message schema
- Rejects malformed JSON
- Rejects oversized requests
- Rejects events with missing required fields
- Rejects unsupported state values
- Prevents duplicate event recording using `run_id` and `sequence`
- Stores accepted events in JSON Lines format
- Adds a receiver-side UTC timestamp
- Never evaluates message content as code

The M5 event schema contains:

```text
schema_version
run_id
sequence
module
state
timestamp_utc
summary
```

#### Windows event sender

Created:

```text
windows/simulator/sender.py
```

The sender:

- Sends JSON events to the Kali receiver
- Uses a finite network timeout
- Uses a maximum of three retry attempts
- Stops cleanly if the receiver is unavailable
- Generates unique run IDs
- Assigns sequence numbers to events
- Includes a single-event communication test
- Includes a duplicate-event test
- Includes a finite heartbeat test

The heartbeat test sends five synthetic status messages at a fixed interval and then stops automatically.

#### M5 validation and evidence

The following tests were completed:

- Single valid event accepted
- Duplicate event detected without creating a second log entry
- Five-message heartbeat run accepted
- Malformed JSON rejected
- Missing required fields rejected
- Oversized request rejected
- Receiver-unavailable condition handled with bounded retries
- Wireshark capture confirmed Windows-to-Kali traffic on port `8001`
- Receiver event log matched the expected test activity

Raw private receiver logs are not stored directly in the repository. A sanitised sample is stored under:

```text
evidence/sanitised/m5/sample-events.jsonl
```

Sanitised screenshots and test evidence are stored under:

```text
evidence/sanitised/m5/
```

**Status:** Completed

### Milestone M6 – Controlled Scheduled Execution

Ran a harmless Python status check manually and then once through Windows Task Scheduler. Each invocation appended one JSON record with a unique run ID and UTC timestamp. The script only writes its status log.

- Ran `python scheduled_demo.py` from the simulator directory for the manual check.
- Configured `BusinessLab-Status-Demo` to run once at 3:05 AM on 5 December 2026 (Windows VM time), while the normal `cyberlab` account was logged on, with highest privileges unchecked.
- Used **Start a program** with the VM's Python executable, the quoted absolute path to `scheduled_demo.py` as the argument, and the simulator directory as the working directory.
- Verified that Task Scheduler recorded a last run at 3:05:00 AM with result `0x0`.
- Disabled the task and confirmed its disabled state in PowerShell. The log count check returned two entries. Deleted the named task and verified that it no longer existed.

| Run | Execution time on 5 December 2026 (UTC) | Recorded state |
| --- | --- | --- |
| Manual | 10:50:56.071054 | completed |
| Scheduled | 11:05:01.406960 | completed |

The [sanitised execution log](evidence/sanitised/m6/sample-scheduled-log.jsonl) preserves both M6 records. The Python installation directory and absolute working directory are represented by placeholders. The private runtime log is written under the Windows project’s `logs/` directory.

The Windows VM clock above and the UTC log timestamps are separate recorded time bases; no timezone conversion has been inferred.

The original screenshots are included unchanged under `evidence/sanitised/m6/`:

- [m6-manual-execution.png](evidence/sanitised/m6/m6-manual-execution.png)
- [m6-task-general.png](evidence/sanitised/m6/m6-task-general.png)
- [m6-one-time-trigger.png](evidence/sanitised/m6/m6-one-time-trigger.png)
- [m6-python-action.png](evidence/sanitised/m6/m6-python-action.png)
- [m6-scheduled-result-0x0.png](evidence/sanitised/m6/m6-scheduled-result-0x0.png)
- [m6-execution-log.png](evidence/sanitised/m6/m6-execution-log.png)
- [m6-task-disabled.png](evidence/sanitised/m6/m6-task-disabled.png)
- [m6-disabled-state-verification.png](evidence/sanitised/m6/m6-disabled-state-verification.png)
- [m6-log-entry-count.png](evidence/sanitised/m6/m6-log-entry-count.png)
- [m6-task-deletion-verification.png](evidence/sanitised/m6/m6-task-deletion-verification.png)

Path sanitisation applies to the JSONL sample; the screenshots retain the original lab account and paths. The manual-execution screenshot also shows older marker-module records; the sample contains only the two M6 status-check records.

**Status:** Completed

### Milestone M7 – Defence and Integrity Monitoring

#### File integrity monitoring

Used PowerShell to record relative paths and SHA-256 hashes for the five files in `exercise-data`. The Windows VM stored the baseline separately in `monitoring/m7-baseline-20261205-033722.csv`. I created, modified, and removed one disposable file, `m7-integrity-test.txt`, then compared the folder with the original baseline.

| Screenshot | Result |
| --- | --- |
| [Baseline created](evidence/sanitised/m7/m7-baseline-created.png) | Created the SHA-256 baseline for five exercise files. |
| [Baseline verification](evidence/sanitised/m7/m7-baseline-verification.png) | Verified all five files matched before testing. |
| [Added file detected](evidence/sanitised/m7/m7-added-file-detected.png) | Detected the new test file against the original baseline. |
| [Modified file detected](evidence/sanitised/m7/m7-modified-file-detected.png) | Compared the test file’s hash before and after appending text. |
| [Missing file detected](evidence/sanitised/m7/m7-missing-file-detected.png) | Detected the removed test file by comparing live paths with the scan taken after creation. |
| [Post cleanup verification](evidence/sanitised/m7/m7-post-cleanup-verification.png) | Compared the final paths and hashes with the original baseline. All five matched. |

#### Remaining M7 work

- Test detections for unexpected file changes, the scheduled status check, and the simulator’s network status messages against both known activity and legitimate lookalikes.
- Compare Windows execution evidence, Wireshark captures, and receiver logs. Measure the effect of one defensive control at a time and verify that the normal business workflow still works.

**Status:** In progress. File integrity practical completed.

## Safety and Scope

This project is designed only for an isolated personal cybersecurity lab.

- Only synthetic and disposable data is used
- Controlled impact modules are manually initiated
- Testing is restricted to the configured lab environment
- The simulator operates only on the disposable `exercise-data` dataset
- The normal `business-data` dataset remains separate
- Paths are validated before simulator operations
- Controlled file changes are reversible and recorded
- Recovery is verified using file hashes
- Network communication sends only synthetic event metadata
- The Kali receiver does not execute arbitrary commands or message content
- Network retries and heartbeat activity are finite and bounded
- No credential theft, stealth, security-tool interference, or arbitrary remote command execution is implemented
- VM images, snapshots, raw private logs, credentials, keys, and tokens will not be committed to this repository

## Technologies

- Python 3
- VMware Fusion
- Windows 11 ARM64
- Kali Linux ARM64
- Wireshark
- Git and GitHub

## Author

Dilshan Witharanage

Computer Science student specialising in Cyber Security.
