import reflex as rx
from app.components.base_layout import base_layout
from app.states.base_state import BaseState
from app.states.cluster_state import ClusterState

CARD_STYLE = "bg-white dark:bg-gray-800 rounded-xl shadow-md border border-gray-200 dark:border-gray-700 p-6"


def detail_item(label: str, value: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.p(
            label, class_name="font-medium text-sm text-gray-500 dark:text-gray-400"
        ),
        rx.el.p(
            value,
            class_name=rx.cond(
                BaseState.is_light_mode,
                "font-semibold text-gray-800",
                "font-semibold text-gray-200",
            ),
        ),
    )


def status_tab() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Cluster",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-lg font-bold text-gray-800 mb-4",
                    "text-lg font-bold text-gray-200 mb-4",
                ),
            ),
            rx.el.div(
                detail_item("Status", ClusterState.cluster_info["status"]),
                detail_item("Name", ClusterState.cluster_info["name"]),
                detail_item("Title", ClusterState.cluster_info["title"]),
                detail_item("Created at", ClusterState.cluster_info["created_at"]),
                detail_item("Updated at", ClusterState.cluster_info["updated_at"]),
                detail_item("UUID", ClusterState.cluster_info["uuid"]),
                detail_item("Process ID", ClusterState.cluster_info["process_id"]),
                detail_item("K0s Version", ClusterState.cluster_info["k0s_version"]),
                class_name="grid grid-cols-2 md:grid-cols-4 gap-4",
            ),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Services",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "text-lg font-bold text-gray-800",
                        "text-lg font-bold text-gray-200",
                    ),
                ),
                rx.el.button("Add Service"),
                class_name="flex justify-between items-center mb-4",
            ),
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(rx.el.th("Name"), rx.el.th("Plugin"), rx.el.th("URL"))
                ),
                rx.el.tbody(
                    rx.foreach(
                        ClusterState.services,
                        lambda service: rx.el.tr(
                            rx.el.td(service["name"], class_name="font-semibold"),
                            rx.el.td(service["plugin"]),
                            rx.el.td(service["url"]),
                        ),
                    )
                ),
            ),
        ),
        class_name="flex flex-col gap-8",
    )


def settings_tab() -> rx.Component:
    return rx.el.p("Cluster settings management coming soon...")


def tags_tab() -> rx.Component:
    return rx.el.p("Cluster tags management coming soon...")


def access_control_tab() -> rx.Component:
    return rx.el.p("Cluster access control management coming soon...")


def logs_tab() -> rx.Component:
    return rx.el.p("Cluster logs view coming soon...")


def audit_tab() -> rx.Component:
    return rx.el.p("Cluster audit log coming soon...")


def clusters_details() -> rx.Component:
    return base_layout(
        rx.el.div(
            rx.el.h1(
                "Cluster Details",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-3xl font-bold text-gray-800 mb-8",
                    "text-3xl font-bold text-gray-200 mb-8",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.button(
                            "Status",
                            on_click=lambda: ClusterState.set_active_cluster_details_tab(
                                "Status"
                            ),
                            class_name=rx.cond(
                                ClusterState.active_cluster_details_tab == "Status",
                                "border-b-2 border-blue-500 text-blue-500",
                                "text-gray-500",
                            ),
                        ),
                        rx.el.button(
                            "Settings",
                            on_click=lambda: ClusterState.set_active_cluster_details_tab(
                                "Settings"
                            ),
                            class_name=rx.cond(
                                ClusterState.active_cluster_details_tab == "Settings",
                                "border-b-2 border-blue-500 text-blue-500",
                                "text-gray-500",
                            ),
                        ),
                        rx.el.button(
                            "Tags",
                            on_click=lambda: ClusterState.set_active_cluster_details_tab(
                                "Tags"
                            ),
                            class_name=rx.cond(
                                ClusterState.active_cluster_details_tab == "Tags",
                                "border-b-2 border-blue-500 text-blue-500",
                                "text-gray-500",
                            ),
                        ),
                        rx.el.button(
                            "Access Control",
                            on_click=lambda: ClusterState.set_active_cluster_details_tab(
                                "Access Control"
                            ),
                            class_name=rx.cond(
                                ClusterState.active_cluster_details_tab
                                == "Access Control",
                                "border-b-2 border-blue-500 text-blue-500",
                                "text-gray-500",
                            ),
                        ),
                        rx.el.button(
                            "Logs",
                            on_click=lambda: ClusterState.set_active_cluster_details_tab(
                                "Logs"
                            ),
                            class_name=rx.cond(
                                ClusterState.active_cluster_details_tab == "Logs",
                                "border-b-2 border-blue-500 text-blue-500",
                                "text-gray-500",
                            ),
                        ),
                        rx.el.button(
                            "Audit",
                            on_click=lambda: ClusterState.set_active_cluster_details_tab(
                                "Audit"
                            ),
                            class_name=rx.cond(
                                ClusterState.active_cluster_details_tab == "Audit",
                                "border-b-2 border-blue-500 text-blue-500",
                                "text-gray-500",
                            ),
                        ),
                        class_name="flex gap-4 border-b",
                    ),
                    rx.el.div(
                        rx.match(
                            ClusterState.active_cluster_details_tab,
                            ("Status", status_tab()),
                            ("Settings", settings_tab()),
                            ("Tags", tags_tab()),
                            ("Access Control", access_control_tab()),
                            ("Logs", logs_tab()),
                            ("Audit", audit_tab()),
                        ),
                        class_name="py-6",
                    ),
                ),
                class_name=CARD_STYLE,
            ),
            class_name="animate-fade-in",
        )
    )