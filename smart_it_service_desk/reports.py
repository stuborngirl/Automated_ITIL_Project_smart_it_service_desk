from collections import Counter
from datetime import datetime, timedelta
from tickets import TicketManager
from utils import check_sla_breach

class ReportGenerator:
    def __init__(self, ticket_manager):
        self.ticket_manager = ticket_manager

    def generate_daily_summary(self):
        tickets = self.ticket_manager.get_all_tickets()
        total_tickets = len(tickets)
        open_tickets = len(self.ticket_manager.get_open_tickets())
        closed_tickets = total_tickets - open_tickets
        high_priority = len([t for t in tickets if t.priority in ['P1', 'P2']])
        sla_breached = len(self.ticket_manager.get_sla_breached_tickets())

        report = {
            'Total Tickets Raised': total_tickets,
            'Open Tickets': open_tickets,
            'Closed Tickets': closed_tickets,
            'High Priority Tickets': high_priority,
            'SLA Breached Tickets': sla_breached
        }
        return report

    def generate_monthly_trend(self):
        tickets = self.ticket_manager.get_all_tickets()
        if not tickets:
            return {}

        # Most common issue
        issues = [t.issue_description for t in tickets]
        most_common = Counter(issues).most_common(1)[0][0] if issues else 'None'

        # Average resolution time (for closed tickets)
        closed_tickets = [t for t in tickets if t.status == 'Closed']
        if closed_tickets:
            resolutions = []
            for t in closed_tickets:
                created = datetime.fromisoformat(t.created)
                # Assume closed now for simplicity, in real, need closed time
                resolutions.append((datetime.now() - created).total_seconds() / 3600)
            avg_resolution = sum(resolutions) / len(resolutions)
        else:
            avg_resolution = 0

        # Department with most incidents
        depts = [t.department for t in tickets]
        dept_most = Counter(depts).most_common(1)[0][0] if depts else 'None'

        report = {
            'Most Common Issue': most_common,
            'Average Resolution Time (hours)': avg_resolution,
            'Department with Most Incidents': dept_most
        }
        return report

    @staticmethod
    def print_report(report, title):
        width = 50
        print(f"\n{'='*width}")
        print(f"{title.center(width)}")
        print(f"{'='*width}")
        for key, value in report.items():
            print(f"{key:<30}: {value}")
        print(f"{'='*width}")