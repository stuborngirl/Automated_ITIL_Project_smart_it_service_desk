from tickets import TicketManager
from monitor import Monitor
from reports import ReportGenerator
from utils import log_event, backup_tickets, get_escalation_alerts
import os

def print_boxed_message(message, title="Message"):
    width = 50
    print(f"\n{'='*width}")
    print(f"{title.center(width)}")
    print(f"{'='*width}")
    print(message)
    print(f"{'='*width}")

def print_boxed_list(items, title):
    width = 50
    print(f"\n{'='*width}")
    print(f"{title.center(width)}")
    print(f"{'='*width}")
    for item in items:
        print(item)
    print(f"{'='*width}")

def main():
    manager = TicketManager()
    manager.load_tickets()
    monitor = Monitor(manager)
    reporter = ReportGenerator(manager)

    while True:
        width = 50
        print(f"\n{'='*width}")
        print("Smart IT Service Desk Menu".center(width))
        print(f"{'='*width}")
        menu_items = [
            "1. Create Ticket",
            "2. View All Tickets",
            "3. Search Ticket by ID",
            "4. Update Ticket Status",
            "5. Close Ticket",
            "6. Delete Ticket",
            "7. Check System Health",
            "8. Generate Daily Summary Report",
            "9. Generate Monthly Trend Report",
            "10. Check Escalation Alerts",
            "11. Backup Tickets",
            "12. List Ticket IDs",
            "13. Exit"
        ]
        for item in menu_items:
            print(item)
        print(f"{'='*width}")
        
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print_boxed_message("Invalid input. Please enter a number.", "Error")
            continue

        if choice == 1:
            try:
                name = input("Employee Name: ")
                dept = input("Department: ")
                desc = input("Issue Description: ")
                cat = input("Category (Incident/Service Request): ")
                issue_type = input("Issue Type (e.g., Server Down, Laptop Slow): ")
                ticket = manager.create_ticket(name, dept, desc, cat, issue_type)
                print_boxed_message(f"Ticket created with ID: {ticket.id}", "Ticket Created")
                manager.save_tickets()
            except ValueError as e:
                print_boxed_message(f"Error: {e}", "Error")
                log_event(f"Error creating ticket: {e}")

        elif choice == 2:
            tickets = manager.get_all_tickets()
            if not tickets:
                print_boxed_message("No tickets found.", "All Tickets")
            else:
                ticket_lines = [f"ID: {t.id}, Name: {t.employee_name}, Dept: {t.department}, Desc: {t.issue_description}, Priority: {t.priority}, Status: {t.status}" for t in tickets]
                print_boxed_list(ticket_lines, "All Tickets")

        elif choice == 3:
            try:
                tid = input("Enter Ticket ID: ")
                ticket = manager.get_ticket_by_id(tid)
                details = f"ID: {ticket.id}\nName: {ticket.employee_name}\nDept: {ticket.department}\nDesc: {ticket.issue_description}\nPriority: {ticket.priority}\nStatus: {ticket.status}\nCreated: {ticket.created}"
                print_boxed_message(details, "Ticket Details")
            except ValueError as e:
                print_boxed_message(f"Error: {e}", "Error")

        elif choice == 4:
            try:
                tid = input("Enter Ticket ID: ")
                status = input("New Status (Open/In Progress/Closed): ")
                manager.update_ticket_status(tid, status)
                print_boxed_message("Ticket status updated.", "Status Update")
                manager.save_tickets()
            except ValueError as e:
                print_boxed_message(f"Error: {e}", "Error")

        elif choice == 5:
            try:
                tid = input("Enter Ticket ID: ")
                manager.close_ticket(tid)
                print_boxed_message("Ticket closed.", "Ticket Closed")
                manager.save_tickets()
            except ValueError as e:
                print_boxed_message(f"Error: {e}", "Error")

        elif choice == 6:
            try:
                tid = input("Enter Ticket ID: ")
                manager.delete_ticket(tid)
                print_boxed_message("Ticket deleted.", "Ticket Deleted")
                manager.save_tickets()
            except ValueError as e:
                print_boxed_message(f"Error: {e}", "Error")

        elif choice == 7:
            health = monitor.get_system_health()
            health_lines = [
                f"CPU Usage: {health['cpu']:.2f}%",
                f"RAM Usage: {health['ram']:.2f}%",
                f"Disk Free: {health['disk_free']:.2f}%"
            ]
            print_boxed_list(health_lines, "System Health")
            monitor.check_thresholds()  # This will create tickets if needed

        elif choice == 8:
            report = reporter.generate_daily_summary()
            ReportGenerator.print_report(report, "Daily Summary Report")

        elif choice == 9:
            report = reporter.generate_monthly_trend()
            ReportGenerator.print_report(report, "Monthly Trend Report")

        elif choice == 10:
            alerts = get_escalation_alerts([t.to_dict() for t in manager.get_all_tickets()])
            if alerts:
                print_boxed_list(alerts, "Escalation Alerts")
            else:
                print_boxed_message("No escalation alerts.", "Escalation Alerts")

        elif choice == 11:
            backup_tickets([t.to_dict() for t in manager.get_all_tickets()])
            print_boxed_message("Tickets backed up to backup.csv", "Backup Complete")

        elif choice == 12:
            tickets = manager.get_all_tickets()
            if not tickets:
                print_boxed_message("No tickets found.", "Ticket IDs")
            else:
                id_lines = [f"ID: {t.id} - {t.issue_description[:30]}..." for t in tickets]
                print_boxed_list(id_lines, "Available Ticket IDs")

        elif choice == 13:
            print_boxed_message("Thank you for using Smart IT Service Desk!", "Goodbye")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()