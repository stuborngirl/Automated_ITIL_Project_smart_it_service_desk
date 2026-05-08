import json
import csv
import os
from datetime import datetime

DATA_DIR = 'data'
TICKETS_FILE = os.path.join(DATA_DIR, 'tickets.json')
LOGS_FILE = os.path.join(DATA_DIR, 'logs.txt')
BACKUP_FILE = os.path.join(DATA_DIR, 'backup.csv')

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def load_tickets():
    ensure_data_dir()
    if os.path.exists(TICKETS_FILE):
        try:
            with open(TICKETS_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_tickets(tickets):
    ensure_data_dir()
    with open(TICKETS_FILE, 'w') as f:
        json.dump(tickets, f, indent=4, default=str)

def log_event(event):
    ensure_data_dir()
    with open(LOGS_FILE, 'a') as f:
        f.write(f"{datetime.now()}: {event}\n")

def backup_tickets(tickets):
    ensure_data_dir()
    with open(BACKUP_FILE, 'w', newline='') as f:
        if tickets:
            writer = csv.DictWriter(f, fieldnames=tickets[0].keys())
            writer.writeheader()
            writer.writerows(tickets)

def get_priority(issue_type):
    priorities = {
        'server down': 'P1',
        'internet down': 'P2',
        'laptop slow': 'P3',
        'password reset': 'P4'
    }
    return priorities.get(issue_type.lower().strip(), 'P4')  # Case insensitive and strip spaces

def get_sla_hours(priority):
    sla = {
        'P1': 1,
        'P2': 4,
        'P3': 8,
        'P4': 24
    }
    return sla.get(priority, 24)

def check_sla_breach(ticket):
    created = datetime.fromisoformat(ticket['created'])
    sla_hours = get_sla_hours(ticket['priority'])
    if (datetime.now() - created).total_seconds() / 3600 > sla_hours:
        return True
    return False

def get_escalation_alerts(tickets):
    alerts = []
    for ticket in tickets:
        if ticket['status'] != 'Closed':
            created = datetime.fromisoformat(ticket['created'])
            elapsed_hours = (datetime.now() - created).total_seconds() / 3600
            if ticket['priority'] == 'P1' and elapsed_hours > 0.5:
                alerts.append(f"P1 ticket {ticket['id']} unresolved after 30 minutes")
            elif ticket['priority'] == 'P2' and elapsed_hours > 2:
                alerts.append(f"P2 ticket {ticket['id']} unresolved after 2 hours")
            if check_sla_breach(ticket):
                alerts.append(f"SLA breached for ticket {ticket['id']}")
    return alerts