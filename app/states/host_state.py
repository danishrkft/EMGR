import reflex as rx
from typing import TypedDict, Literal
import faker
import random
from datetime import datetime, timedelta


class Host(TypedDict):
    id: int
    hostname: str
    ip: str
    cpu: int
    ram_used: float
    ram_total: float
    cluster: str
    updated: str


class HostState(rx.State):
    """State for the hosts page."""

    all_hosts: list[Host] = []
    search_query: str = ""
    current_page: int = 1
    page_size: int = 15
    show_add_host_modal: bool = False

    @rx.var
    def filtered_hosts(self) -> list[Host]:
        """Return hosts filtered by search query."""
        if not self.search_query:
            return self.all_hosts
        return [
            h
            for h in self.all_hosts
            if self.search_query.lower() in h["hostname"].lower()
            or self.search_query.lower() in h["ip"].lower()
            or self.search_query.lower() in h["cluster"].lower()
        ]

    @rx.var
    def paginated_hosts(self) -> list[Host]:
        """Return the hosts for the current page."""
        start = (self.current_page - 1) * self.page_size
        end = start + self.page_size
        return self.filtered_hosts[start:end]

    @rx.var
    def total_pages(self) -> int:
        """Return the total number of pages."""
        return -(-len(self.filtered_hosts) // self.page_size)

    @rx.event
    def on_load(self):
        if not self.all_hosts:
            self._generate_fake_data()

    def _generate_fake_data(self):
        """Generate fake hosts for demonstration."""
        fake = faker.Faker()
        self.all_hosts = []
        for i in range(50):
            ram_total = random.choice([16, 32, 64, 128])
            ram_used = round(random.uniform(1.0, ram_total * 0.9), 2)
            updated_time = datetime.now() - timedelta(
                days=random.randint(0, 30), hours=random.randint(0, 23)
            )
            self.all_hosts.append(
                {
                    "id": i,
                    "hostname": f"vm-{random.randint(100, 999)}.abyres.local",
                    "ip": fake.ipv4(),
                    "cpu": random.choice([4, 8, 16, 32]),
                    "ram_used": ram_used,
                    "ram_total": float(ram_total),
                    "cluster": f"cluster-{random.randint(1, 5)}",
                    "updated": updated_time.strftime("%d %b %Y, %a %I:%M%p"),
                }
            )

    @rx.event
    def set_page(self, page: int):
        """Set the current page number."""
        self.current_page = max(1, min(page, self.total_pages))

    @rx.event
    def toggle_add_host_modal(self, show: bool):
        self.show_add_host_modal = show

    @rx.event
    def add_host(self, form_data: dict):
        """Add a new host."""
        new_host = {
            "id": len(self.all_hosts),
            "hostname": form_data["hostname"],
            "ip": form_data["ip"],
            "cpu": int(form_data["cpu"]),
            "ram_used": 0.1,
            "ram_total": float(form_data["ram"]),
            "cluster": form_data["cluster"],
            "updated": datetime.now().strftime("%d %b %Y, %a %I:%M%p"),
        }
        self.all_hosts.insert(0, new_host)
        self.show_add_host_modal = False
        return rx.toast.success(f"Host '{form_data['hostname']}' added!")

    @rx.event
    def delete_host(self, host_id: int):
        """Delete a host."""
        host_name = ""
        for h in self.all_hosts:
            if h["id"] == host_id:
                host_name = h["hostname"]
                break
        self.all_hosts = [h for h in self.all_hosts if h["id"] != host_id]
        return rx.toast.error(f"Host '{host_name}' deleted.")

    @rx.event
    def refresh_data(self):
        """Simulates refreshing host data."""
        self._generate_fake_data()
        return rx.toast.info("Host data refreshed.")