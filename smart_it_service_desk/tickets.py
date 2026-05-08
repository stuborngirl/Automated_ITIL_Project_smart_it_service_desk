from datetime import datetime
import uuid
from utils import get_priority, check_sla_breach

class Ticket:
    def __init__(self, employee_name, department, issue_description, category, issue_type):
        self.id = str(uuid.uuid4())[:8]  # Short ID
        self.employee_name = employee_name
        self.department = department
        self.issue_description = issue_description
        self.category = category
        self.priority = get_priority(issue_type)
        self.status = 'Open'
        self.created = datetime.now().isoformat()
        self.issue_type = issue_type

    def update_status(self, status):
        self.status = status

    def to_dict(self):
        return {
            'id': self.id,
            'employee_name': self.employee_name,
            'department': self.department,
            'issue_description': self.issue_description,
            'category': self.category,
            'priority': self.priority,
            'status': self.status,
            'created': self.created,
            'issue_type': self.issue_type
        }

    @staticmethod
    def from_dict(data):
        ticket = Ticket(data['employee_name'], data['department'], data['issue_description'], data['category'], data['issue_type'])
        ticket.id = data['id']
        ticket.status = data['status']
        ticket.created = data['created']
        # Recalculate priority in case the mapping changed
        from utils import get_priority
        ticket.priority = get_priority(data['issue_type'])
        return ticket

class IncidentTicket(Ticket):
    def __init__(self, employee_name, department, issue_description, category, issue_type):
        super().__init__(employee_name, department, issue_description, category, issue_type)
        self.incident_type = 'Incident'

class ServiceRequest(Ticket):
    def __init__(self, employee_name, department, issue_description, category, issue_type):
        super().__init__(employee_name, department, issue_description, category, issue_type)
        self.request_type = 'Service Request'

class ProblemRecord(Ticket):
    def __init__(self, employee_name, department, issue_description, category, issue_type, occurrences):
        super().__init__(employee_name, department, issue_description, category, issue_type)
        self.occurrences = occurrences
        self.problem_type = 'Problem'

    def escalate_to_problem(self):
        return f"Problem Record created for repeated issue: {self.issue_description}"

class TicketManager:
    def __init__(self):
        self.tickets = []
        self.problem_threshold = 5
        self.issue_counts = {}

    def load_tickets(self):
        from utils import load_tickets
        data = load_tickets()
        self.tickets = [Ticket.from_dict(d) for d in data]

    def save_tickets(self):
        from utils import save_tickets
        save_tickets([t.to_dict() for t in self.tickets])

    def create_ticket(self, employee_name, department, issue_description, category, issue_type):
        if not issue_description.strip():
            raise ValueError("Issue description cannot be empty")
        ticket_class = IncidentTicket if category == 'Incident' else ServiceRequest
        ticket = ticket_class(employee_name, department, issue_description, category, issue_type)
        self.tickets.append(ticket)
        self.issue_counts[issue_description] = self.issue_counts.get(issue_description, 0) + 1
        if self.issue_counts[issue_description] >= self.problem_threshold:
            problem = ProblemRecord(employee_name, department, issue_description, 'Problem', issue_type, self.issue_counts[issue_description])
            self.tickets.append(problem)
        from utils import log_event
        log_event(f"Ticket created: {ticket.id}")
        return ticket

    def get_ticket_by_id(self, ticket_id):
        ticket_id = ticket_id.strip()
        for ticket in self.tickets:
            if ticket.id == ticket_id:
                return ticket
        raise ValueError("Ticket ID not found")

    def update_ticket_status(self, ticket_id, status):
        ticket = self.get_ticket_by_id(ticket_id)
        ticket.update_status(status)
        from utils import log_event
        log_event(f"Ticket updated: {ticket_id} to {status}")

    def close_ticket(self, ticket_id):
        self.update_ticket_status(ticket_id, 'Closed')

    def delete_ticket(self, ticket_id):
        ticket = self.get_ticket_by_id(ticket_id)
        self.tickets.remove(ticket)
        from utils import log_event
        log_event(f"Ticket deleted: {ticket_id}")

    def get_all_tickets(self):
        return self.tickets

    def get_open_tickets(self):
        return [t for t in self.tickets if t.status != 'Closed']

    def get_sla_breached_tickets(self):
        return [t for t in self.tickets if check_sla_breach(t.to_dict()) and t.status != 'Closed']