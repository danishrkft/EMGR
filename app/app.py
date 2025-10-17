import reflex as rx
from app.pages.index import index
from app.pages.dashboard import dashboard
from app.states.auth_state import AuthState
from app.states.base_state import BaseState
from app.states.dashboard_state import DashboardState
from app.states.domain_state import DomainState
from app.states.host_state import HostState
from app.states.service_state import ServiceState
from app.pages.domains import domains
from app.pages.hosts import hosts
from app.pages.clusters_details import clusters_details
from app.pages.clusters_services import clusters_services
from app.pages.clusters_object_storage import clusters_object_storage

app = rx.App(
    theme=rx.theme(appearance="light", accent_color="blue", radius="large"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/", title="Login", on_load=AuthState.check_login_status)
app.add_page(
    dashboard,
    route="/dashboard",
    title="Dashboard",
    on_load=[AuthState.check_login_status, DashboardState.on_load],
)
app.add_page(
    domains,
    route="/domains",
    title="Domains",
    on_load=[AuthState.check_login_status, DomainState.on_load],
)
app.add_page(
    hosts,
    route="/hosts",
    title="Hosts",
    on_load=[AuthState.check_login_status, HostState.on_load],
)
app.add_page(
    clusters_details,
    route="/clusters/details",
    title="Clusters - Details",
    on_load=AuthState.check_login_status,
)
app.add_page(
    clusters_services,
    route="/clusters/services",
    title="Clusters - Services",
    on_load=[AuthState.check_login_status, ServiceState.on_load],
)
app.add_page(
    clusters_object_storage,
    route="/clusters/object-storage",
    title="Clusters - Object Storage",
    on_load=AuthState.check_login_status,
)