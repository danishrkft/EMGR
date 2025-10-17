import reflex as rx
from typing import TypedDict, Literal


class Notification(TypedDict):
    id: int
    title: str
    description: str
    time: str
    read: bool


class BaseState(rx.State):
    """State for global UI components and theme."""

    is_sidebar_open: bool = True
    active_page: str = "Dashboard"
    show_notifications: bool = False
    show_profile: bool = False
    show_help: bool = False
    theme: str = "light"
    notifications: list[Notification] = [
        {
            "id": 1,
            "title": "New Host Added",
            "description": "Host 'vm-221' was successfully added.",
            "time": "5m ago",
            "read": False,
        },
        {
            "id": 2,
            "title": "Cluster Warning",
            "description": "Cluster 'prod-cluster' has high CPU usage.",
            "time": "30m ago",
            "read": False,
        },
        {
            "id": 3,
            "title": "Service Deployed",
            "description": "PostgreSQL service deployed on 'dev-cluster'.",
            "time": "1h ago",
            "read": True,
        },
        {
            "id": 4,
            "title": "System Update",
            "description": "EMGR will undergo maintenance at 2 AM.",
            "time": "3h ago",
            "read": True,
        },
    ]

    @rx.var
    def is_light_mode(self) -> bool:
        """Returns True if the theme is light, False otherwise."""
        return self.theme == "light"

    @rx.event
    def toggle_theme(self):
        """Toggles the color theme between light and dark mode."""
        self.theme = "dark" if self.is_light_mode else "light"

    @rx.var
    def unread_notifications_count(self) -> int:
        return sum((1 for n in self.notifications if not n["read"]))

    @rx.event
    def toggle_sidebar(self):
        self.is_sidebar_open = not self.is_sidebar_open

    @rx.event
    def set_active_page(self, page_name: str):
        self.active_page = page_name
        self.show_profile = False
        self.show_notifications = False
        self.show_help = False

    @rx.event
    def toggle_notifications(self):
        self.show_notifications = not self.show_notifications
        self.show_profile = False
        self.show_help = False

    @rx.event
    def toggle_profile(self):
        self.show_profile = not self.show_profile
        self.show_notifications = False
        self.show_help = False

    @rx.event
    def toggle_help(self):
        self.show_help = not self.show_help
        self.show_profile = False
        self.show_notifications = False

    @rx.event
    def mark_notification_as_read(self, notification_id: int):
        for i, notification in enumerate(self.notifications):
            if notification["id"] == notification_id:
                self.notifications[i]["read"] = True
                break