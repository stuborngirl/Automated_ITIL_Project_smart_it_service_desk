# Smart IT Service Desk & System Monitoring Automation

This is a Python-based automation system for IT support operations at TechNova Solutions.

## Features

- **Ticket Management**: Create, view, update, close, and delete support tickets.
- **Priority System**: Automatic priority assignment based on issue type.
- **SLA Management**: Track SLA timers and generate escalation alerts.
- **System Monitoring**: Monitor CPU, RAM, and Disk usage, auto-create tickets on thresholds.
- **File Handling & Logging**: Store tickets in JSON, logs in TXT, backup in CSV.
- **OOP Design**: Classes for Ticket, IncidentTicket, ServiceRequest, ProblemRecord, Monitor, ReportGenerator.
- **ITIL Concepts**: Incident Management, Service Request Management, Problem Management.
- **Reports**: Daily summary and monthly trend reports.

## Installation

1. Ensure Python 3.12+ is installed.
2. Install dependencies: `pip install psutil`
3. Run `main.py`

## Usage

Run the main.py file and follow the menu options.

## Folder Structure

```
smart_it_service_desk/
├── main.py
├── tickets.py
├── monitor.py
├── reports.py
├── utils.py
├── data/
│   ├── tickets.json
│   ├── logs.txt
│   └── backup.csv
└── README.md
```

## Debugging

During development, used:

- Breakpoints in main loop for menu choices.
- Variable watch for ticket objects.
- Step execution in ticket creation.
- Error tracing through logs for exceptions.
