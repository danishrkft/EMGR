import reflex as rx
from typing import TypedDict, Literal
import faker


class Domain(TypedDict):
    id: int
    name: str
    title: str


class DomainUser(TypedDict):
    id: int
    name: str
    email: str
    role: Literal["Admin", "Member"]
    tenants: list[str]


class DomainState(rx.State):
    """State for the domains page."""

    domains_count: int = 50
    tenants_count: int = 12
    users_count: int = 150
    all_domains: list[Domain] = []
    search_query: str = ""
    current_page: int = 1
    page_size: int = 10
    show_add_domain_modal: bool = False
    show_add_user_modal: bool = False
    selected_domain: Domain | None = None
    active_domain_tab: str = "Settings"
    domain_users: list[DomainUser] = []

    @rx.var
    def filtered_domains(self) -> list[Domain]:
        """Return domains filtered by search query."""
        if not self.search_query:
            return self.all_domains
        return [
            d
            for d in self.all_domains
            if self.search_query.lower() in d["name"].lower()
            or self.search_query.lower() in d["title"].lower()
        ]

    @rx.var
    def paginated_domains(self) -> list[Domain]:
        """Return the domains for the current page."""
        start = (self.current_page - 1) * self.page_size
        end = start + self.page_size
        return self.filtered_domains[start:end]

    @rx.var
    def total_pages(self) -> int:
        """Return the total number of pages."""
        return -(-len(self.filtered_domains) // self.page_size)

    @rx.event
    def on_load(self):
        if not self.all_domains:
            self._generate_fake_data()

    def _generate_fake_data(self):
        """Generate fake domains and users for demonstration."""
        fake = faker.Faker()
        self.all_domains = [
            {"id": i, "name": fake.domain_name(), "title": fake.company()}
            for i in range(50)
        ]
        self.domain_users = [
            {
                "id": i,
                "name": fake.name(),
                "email": fake.email(),
                "role": fake.random_element(elements=("Admin", "Member")),
                "tenants": [fake.word() for _ in range(fake.random_int(1, 3))],
            }
            for i in range(20)
        ]

    @rx.event
    def set_page(self, page: int):
        """Set the current page number."""
        self.current_page = page

    @rx.event
    def toggle_add_domain_modal(self, show: bool):
        self.show_add_domain_modal = show

    @rx.event
    def add_domain(self, form_data: dict):
        """Add a new domain."""
        self.all_domains.insert(0, {"id": len(self.all_domains), **form_data})
        self.domains_count += 1
        self.show_add_domain_modal = False
        return rx.toast.success(f"Domain '{form_data['title']}' added!")

    @rx.event
    def delete_domain(self, domain_id: int):
        """Delete a domain."""
        domain_title = ""
        for d in self.all_domains:
            if d["id"] == domain_id:
                domain_title = d["title"]
                break
        self.all_domains = [d for d in self.all_domains if d["id"] != domain_id]
        self.domains_count -= 1
        return rx.toast.error(f"Domain '{domain_title}' deleted.")

    @rx.event
    def select_domain(self, domain: Domain):
        """Select a domain to view its details."""
        self.selected_domain = domain
        self.active_domain_tab = "Settings"

    @rx.event
    def deselect_domain(self):
        """Go back to the domains list."""
        self.selected_domain = None

    @rx.event
    def set_active_domain_tab(self, tab: str):
        self.active_domain_tab = tab

    @rx.event
    def update_domain_settings(self, form_data: dict):
        """Update the settings of the selected domain."""
        if self.selected_domain:
            domain_id = self.selected_domain["id"]
            for i, domain in enumerate(self.all_domains):
                if domain["id"] == domain_id:
                    self.all_domains[i]["title"] = form_data["title"]
                    self.selected_domain["title"] = form_data["title"]
                    break
            return rx.toast.info("Domain settings updated.")

    @rx.event
    def toggle_add_user_modal(self, show: bool):
        self.show_add_user_modal = show

    @rx.event
    def add_user(self, form_data: dict):
        """Add a new user to the domain."""
        fake = faker.Faker()
        new_user = {
            "id": len(self.domain_users),
            "name": fake.name(),
            "email": form_data["email"],
            "role": form_data["role"],
            "tenants": ["default"],
        }
        self.domain_users.insert(0, new_user)
        self.show_add_user_modal = False
        return rx.toast.success(f"User '{form_data['email']}' added.")