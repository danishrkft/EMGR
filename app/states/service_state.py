import reflex as rx
from typing import TypedDict, Literal, Any
import faker
import random
from datetime import datetime, timedelta


class Service(TypedDict):
    id: int
    name: str
    plugin: Literal["Data Platform", "PostgreSQL"]
    updated: str
    status: str


class ServiceState(rx.State):
    """State for the services page and service details."""

    all_services: list[Service] = []
    selected_service: Service | None = None
    show_add_service_modal: bool = False
    add_service_step: int = 1
    service_type_to_add: str = ""
    active_service_tab: str = "Status"
    service_details: dict = {}
    service_urls: list[dict] = []
    pods: list[dict] = []
    background_tasks: list[dict] = []

    @rx.event
    def on_load(self):
        if not self.all_services:
            self._generate_fake_services()

    def _generate_fake_services(self):
        self.all_services = [
            {
                "id": 1,
                "name": "Elixir",
                "plugin": "Data Platform",
                "updated": "8 Oct 2025, Mon 3:27PM",
                "status": "Running",
            },
            {
                "id": 2,
                "name": "Postgres-Main",
                "plugin": "PostgreSQL",
                "updated": "7 Oct 2025, Sun 1:15PM",
                "status": "Running",
            },
        ]

    @rx.event
    def toggle_add_service_modal(self, show: bool):
        self.show_add_service_modal = show
        if not show:
            self.add_service_step = 1
            self.service_type_to_add = ""

    @rx.event
    def select_service_type(self, service_type: str):
        self.service_type_to_add = service_type
        self.add_service_step = 2

    @rx.event
    def next_add_service_step(self, form_data: dict):
        self.add_service_step = 3

    @rx.event
    def previous_add_service_step(self):
        if self.add_service_step > 1:
            self.add_service_step -= 1

    @rx.event
    def create_service(self, form_data: dict):
        """Final step to create the service."""
        new_service_name = "New-Service"
        for d in self.all_services:
            if d["name"] == new_service_name:
                new_service_name += f"-{random.randint(1, 100)}"
        new_service = {
            "id": len(self.all_services) + 1,
            "name": new_service_name,
            "plugin": self.service_type_to_add,
            "updated": datetime.now().strftime("%d %b %Y, %a %I:%M%p"),
            "status": "Provisioning",
        }
        self.all_services.insert(0, new_service)
        self.toggle_add_service_modal(False)
        return rx.toast.success(f"Service '{new_service_name}' is being created.")

    @rx.event
    def select_service(self, service: Service):
        self.selected_service = service
        self._load_fake_service_details(service)

    @rx.event
    def deselect_service(self):
        self.selected_service = None
        self.service_details = {}

    @rx.event
    def set_active_service_tab(self, tab: str):
        self.active_service_tab = tab

    def _load_fake_service_details(self, service: Service):
        """Generate fake data for the selected service's detail view."""
        fake = faker.Faker()
        self.service_details = {
            "status": service["status"],
            "name": service["name"],
            "title": f"{service['name']} Service",
            "created_at": fake.past_datetime(start_date="-30d").isoformat(),
            "updated_at": fake.past_datetime(start_date="-1d").isoformat(),
            "uuid": str(fake.uuid4()),
            "plugin": service["plugin"],
        }
        self.service_urls = [
            {
                "name": "Primary Endpoint",
                "url": f"https://{service['name'].lower()}.emgr.io",
            },
            {
                "name": "Metrics",
                "url": f"https://{service['name'].lower()}.emgr.io/metrics",
            },
        ]
        self.pods = [
            {
                "name": f"{service['name'].lower()}-{fake.lexify(text='?????????')}",
                "ready": "1/1",
                "status": "Running",
                "restarts": 0,
                "created_at": fake.past_datetime(start_date="-1d").isoformat(),
                "ip": fake.ipv4(),
                "node": f"worker-0{random.randint(1, 2)}",
            }
            for _ in range(3)
        ]
        self.background_tasks = [
            {
                "status": "Completed",
                "name": f"Initial Sync - {fake.past_datetime(start_date='-1h').isoformat()}",
                "progress": 100,
            }
        ]