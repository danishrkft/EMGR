import reflex as rx
from typing import TypedDict, Literal
import datetime


class ChartData(TypedDict):
    name: str
    value: float


class LineChartData(TypedDict):
    time: str
    value: float


class ClusterEvent(TypedDict):
    timestamp: str
    user: str
    action: str
    details: str


class DashboardState(rx.State):
    """State for the dashboard page."""

    tenant_admins: int = 5
    tenant_members: int = 25
    hosts_running: int = 2
    hosts_total: int = 2
    clusters_running: int = 1
    clusters_total: int = 2
    host_os: str = "Ubuntu 22.04 LTS"
    host_ip: str = "192.168.1.101"
    host_hostname: str = "prod-worker-01"
    host_agent_status: Literal["Running", "Stopped"] = "Running"
    host_cpu_cores: int = 8
    host_cpu_speed: float = 2.29
    host_memory_gb: float = 15.39
    cpu_usage_data: list[LineChartData] = [
        {"time": "-5m", "value": 15},
        {"time": "-4m", "value": 20},
        {"time": "-3m", "value": 18},
        {"time": "-2m", "value": 25},
        {"time": "-1m", "value": 22},
        {"time": "now", "value": 30},
    ]
    memory_usage_data: list[LineChartData] = [
        {"time": "-5m", "value": 45},
        {"time": "-4m", "value": 48},
        {"time": "-3m", "value": 50},
        {"time": "-2m", "value": 52},
        {"time": "-1m", "value": 55},
        {"time": "now", "value": 58},
    ]
    network_io_data: list[LineChartData] = [
        {"time": "-5m", "value": 5.2},
        {"time": "-4m", "value": 6.1},
        {"time": "-3m", "value": 4.8},
        {"time": "-2m", "value": 7.0},
        {"time": "-1m", "value": 6.5},
        {"time": "now", "value": 8.1},
    ]
    storage_total_gb: float = 465.4
    storage_used_gb: float = 120.5
    uptime_hours: int = 7
    uptime_minutes: int = 43

    @rx.event
    def on_load(self):
        pass

    @rx.var
    def storage_data(self) -> list[ChartData]:
        used_percent = (
            self.storage_used_gb / self.storage_total_gb * 100
            if self.storage_total_gb > 0
            else 0
        )
        available_percent = 100 - used_percent
        return [
            {"name": "Used", "value": round(used_percent, 1)},
            {"name": "Available", "value": round(available_percent, 1)},
        ]

    cluster_status: Literal["Healthy", "Warning", "Critical"] = "Healthy"
    cluster_performance_data: list[dict] = [
        {"time": "-30m", "cpu": 25, "memory": 60, "disk": 40},
        {"time": "-20m", "cpu": 30, "memory": 62, "disk": 41},
        {"time": "-10m", "cpu": 28, "memory": 65, "disk": 42},
        {"time": "now", "cpu": 35, "memory": 68, "disk": 45},
    ]
    cluster_resource_utilization: list[ChartData] = [
        {"name": "CPU", "value": 75},
        {"name": "Memory", "value": 85},
        {"name": "Storage", "value": 60},
    ]
    cluster_recent_events: list[ClusterEvent] = [
        {
            "timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
            "user": "system",
            "action": "SCALE_UP",
            "details": "Scaled up worker nodes to 3",
        },
        {
            "timestamp": (
                datetime.datetime.now() - datetime.timedelta(minutes=5)
            ).strftime("%H:%M:%S"),
            "user": "admin",
            "action": "DEPLOY_SERVICE",
            "details": "Service 'data-pipeline' deployed",
        },
    ]