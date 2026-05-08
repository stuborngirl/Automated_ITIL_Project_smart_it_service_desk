import psutil
from tickets import TicketManager
from utils import log_event

class Monitor:
    def __init__(self, ticket_manager):
        self.ticket_manager = ticket_manager
        self.cpu_threshold = 90
        self.ram_threshold = 95
        self.disk_threshold = 10  # Free space < 10%

    def get_cpu_usage(self):
        return psutil.cpu_percent(interval=1)

    def get_ram_usage(self):
        return psutil.virtual_memory().percent

    def get_disk_usage(self):
        disk = psutil.disk_usage('/')
        free_percent = (disk.free / disk.total) * 100
        return free_percent

    def check_thresholds(self):
        cpu = self.get_cpu_usage()
        ram = self.get_ram_usage()
        disk_free = self.get_disk_usage()

        alerts = []
        if cpu > self.cpu_threshold:
            alerts.append(f"High CPU usage: {cpu:.2f}%")
        if ram > self.ram_threshold:
            alerts.append(f"High RAM usage: {ram:.2f}%")
        if disk_free < self.disk_threshold:
            alerts.append(f"Low disk space: {disk_free:.2f}% free")

        for alert in alerts:
            self.create_alert_ticket(alert)

    def create_alert_ticket(self, description):
        try:
            ticket = self.ticket_manager.create_ticket('System', 'IT', description, 'Incident', 'Server Down')
            log_event(f"System alert ticket created: {ticket.id}")
        except Exception as e:
            log_event(f"Error creating alert ticket: {e}")

    def get_system_health(self):
        return {
            'cpu': self.get_cpu_usage(),
            'ram': self.get_ram_usage(),
            'disk_free': self.get_disk_usage()
        }