import reflex as rx
from typing import TypedDict, Literal, Any
import faker
import random
from datetime import datetime, timedelta


class ClusterInfo(TypedDict):
    status: str
    name: str
    title: str
    created_at: str
    updated_at: str
    uuid: str
    process_id: str
    k0s_version: str


class ClusterService(TypedDict):
    name: str
    plugin: Literal["Data Platform", "PostgreSQL"]
    url: str


class BackgroundTask(TypedDict):
    status: str
    name: str
    progress: int


class ClusterHost(TypedDict):
    hostname: str
    ip: str
    last_updated: str


class ClusterState(rx.State):
    """State for the cluster pages."""

    cluster_info: ClusterInfo = {
        "status": "Healthy",
        "name": "prod-cluster-1",
        "title": "Production Cluster 1",
        "created_at": "2023-10-26 10:00:00",
        "updated_at": "2023-11-28 15:30:00",
        "uuid": "f81d4fae-7dec-11d0-a765-00a0c91e6bf6",
        "process_id": "12345",
        "k0s_version": "v1.28.2+k0s.0",
    }
    services: list[ClusterService] = [
        {
            "name": "Elixir",
            "plugin": "Data Platform",
            "url": "elixir.prod.svc.cluster.local",
        },
        {
            "name": "CustomerDB",
            "plugin": "PostgreSQL",
            "url": "customerdb.prod.svc.cluster.local",
        },
    ]
    background_tasks: list[BackgroundTask] = [
        {"status": "Completed", "name": "Backup-2023-11-28", "progress": 100},
        {"status": "Running", "name": "Sync-2023-11-28", "progress": 75},
    ]
    controller_hosts: list[ClusterHost] = [
        {"hostname": "controller-01", "ip": "10.0.0.1", "last_updated": "2 min ago"}
    ]
    worker_hosts: list[ClusterHost] = [
        {"hostname": "worker-01", "ip": "10.0.0.11", "last_updated": "5 min ago"},
        {"hostname": "worker-02", "ip": "10.0.0.12", "last_updated": "5 min ago"},
    ]
    active_cluster_details_tab: str = "Status"

    @rx.event
    def set_active_cluster_details_tab(self, tab: str):
        self.active_cluster_details_tab = tab