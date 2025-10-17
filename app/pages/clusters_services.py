import reflex as rx
from app.components.base_layout import base_layout
from app.states.base_state import BaseState
from app.states.service_state import ServiceState

CARD_STYLE = "bg-white dark:bg-gray-800 rounded-xl shadow-md border border-gray-200 dark:border-gray-700 p-6"
TEXT_COLOR = rx.cond(BaseState.is_light_mode, "text-gray-800", "text-gray-200")
INPUT_STYLE = "w-full p-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-700 focus:ring-2 focus:ring-blue-500"


def add_service_step1() -> rx.Component:
    return rx.el.div(
        rx.el.h2("Add New Service - Select Type", class_name="text-lg font-bold"),
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Data Platform",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "font-bold text-lg text-gray-800",
                        "font-bold text-lg text-gray-200",
                    ),
                ),
                rx.el.p(
                    "A complete data platform with Gitea, Superset, Trino, etc.",
                    class_name="text-sm text-gray-500 dark:text-gray-400",
                ),
                rx.el.button(
                    "Add",
                    on_click=lambda: ServiceState.select_service_type("Data Platform"),
                    class_name="mt-4",
                ),
                class_name="p-6 border rounded-lg hover:shadow-lg transition-shadow",
            ),
            rx.el.div(
                rx.el.h3(
                    "PostgreSQL",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "font-bold text-lg text-gray-800",
                        "font-bold text-lg text-gray-200",
                    ),
                ),
                rx.el.p(
                    "A standalone PostgreSQL database service.",
                    class_name="text-sm text-gray-500 dark:text-gray-400",
                ),
                rx.el.button(
                    "Add",
                    on_click=lambda: ServiceState.select_service_type("PostgreSQL"),
                    class_name="mt-4",
                ),
                class_name="p-6 border rounded-lg hover:shadow-lg transition-shadow",
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6",
        ),
        rx.radix.primitives.dialog.close(
            rx.el.button(
                "Cancel",
                on_click=lambda: ServiceState.toggle_add_service_modal(False),
                class_name="mt-8",
            )
        ),
    )


def add_service_step2() -> rx.Component:
    return rx.el.form(
        rx.el.h2(
            f"Add {ServiceState.service_type_to_add} - Deployment",
            class_name="text-lg font-bold",
        ),
        rx.el.div(
            rx.el.label("Deployment Name", class_name="text-sm font-medium"),
            rx.el.input(
                name="deployment_name",
                placeholder="e.g. my-data-platform",
                class_name=f"mt-1 {INPUT_STYLE}",
            ),
            class_name="my-4",
        ),
        rx.el.div(
            rx.el.label("Deployment Title", class_name="text-sm font-medium"),
            rx.el.input(
                name="deployment_title",
                placeholder="e.g. My Data Platform",
                class_name=f"mt-1 {INPUT_STYLE}",
            ),
            class_name="my-4",
        ),
        rx.el.div(
            rx.el.button(
                "Back", on_click=ServiceState.previous_add_service_step, type="button"
            ),
            rx.el.button("Next: Configuration", type="submit"),
            class_name="flex justify-between mt-6",
        ),
        on_submit=ServiceState.next_add_service_step,
    )


def add_service_step3() -> rx.Component:
    return rx.el.form(
        rx.el.h2(
            f"Add {ServiceState.service_type_to_add} - Configuration",
            class_name="text-lg font-bold",
        ),
        rx.el.p("Enter configuration details."),
        rx.el.div(
            rx.el.button(
                "Back", on_click=ServiceState.previous_add_service_step, type="button"
            ),
            rx.el.button("Create Service", type="submit"),
            class_name="flex justify-between mt-6",
        ),
        on_submit=ServiceState.create_service,
        class_name="max-h-[70vh] overflow-y-auto p-1",
    )


def add_service_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(
                "Add Service",
                on_click=lambda: ServiceState.toggle_add_service_modal(True),
            )
        ),
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            ),
            rx.radix.primitives.dialog.content(
                rx.match(
                    ServiceState.add_service_step,
                    (1, add_service_step1()),
                    (2, add_service_step2()),
                    (3, add_service_step3()),
                    rx.el.p("Invalid step"),
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white dark:bg-gray-800 rounded-xl shadow-2xl p-6 w-full max-w-lg z-50",
            ),
        ),
        open=ServiceState.show_add_service_modal,
        on_open_change=ServiceState.toggle_add_service_modal,
    )


def service_list_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "Manage Services",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-xl font-bold text-gray-800",
                    "text-xl font-bold text-gray-200",
                ),
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("refresh-cw"),
                    class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700",
                ),
                add_service_modal(),
                class_name="flex items-center gap-4",
            ),
            class_name="flex justify-between items-center mb-4",
        ),
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    rx.el.th("Name"),
                    rx.el.th("Plugin"),
                    rx.el.th("Updated"),
                    rx.el.th("Actions", class_name="text-right"),
                )
            ),
            rx.el.tbody(
                rx.foreach(
                    ServiceState.all_services,
                    lambda service: rx.el.tr(
                        rx.el.td(
                            rx.el.div(
                                rx.icon(
                                    "square_check",
                                    size=16,
                                    class_name="text-green-500 mr-2",
                                ),
                                rx.el.a(
                                    service["name"],
                                    class_name="font-semibold hover:underline cursor-pointer",
                                    on_click=lambda: ServiceState.select_service(
                                        service
                                    ),
                                ),
                                class_name="flex items-center",
                            )
                        ),
                        rx.el.td(service["plugin"]),
                        rx.el.td(service["updated"]),
                        rx.el.td(
                            rx.el.div(
                                rx.el.button(
                                    rx.icon("pencil"),
                                    class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700",
                                ),
                                rx.el.button(
                                    rx.icon("trash-2"),
                                    class_name="p-2 rounded-lg bg-red-100 text-red-600 dark:bg-red-900/50 dark:text-red-400",
                                ),
                                class_name="flex justify-end gap-2",
                            )
                        ),
                    ),
                )
            ),
        ),
    )


def service_detail_status_tab() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Service Details",
            class_name=rx.cond(
                BaseState.is_light_mode,
                "text-lg font-bold text-gray-800 mb-4",
                "text-lg font-bold text-gray-200 mb-4",
            ),
        ),
        rx.el.div(
            detail_item("Status", ServiceState.service_details["status"]),
            detail_item("Name", ServiceState.service_details["name"]),
            detail_item("Plugin", ServiceState.service_details["plugin"]),
            detail_item("UUID", ServiceState.service_details["uuid"]),
            class_name="grid grid-cols-2 md:grid-cols-4 gap-4",
        ),
        class_name="flex flex-col gap-6",
    )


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


def service_detail_view() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            "Back to Services",
            on_click=ServiceState.deselect_service,
            class_name="mb-6",
        ),
        rx.el.h2(
            f"Service: {ServiceState.selected_service['name']}",
            class_name=rx.cond(
                BaseState.is_light_mode,
                "text-2xl font-bold text-gray-800 mb-4",
                "text-2xl font-bold text-gray-200 mb-4",
            ),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    "Status",
                    on_click=lambda: ServiceState.set_active_service_tab("Status"),
                    class_name=rx.cond(
                        ServiceState.active_service_tab == "Status",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Settings",
                    on_click=lambda: ServiceState.set_active_service_tab("Settings"),
                    class_name=rx.cond(
                        ServiceState.active_service_tab == "Settings",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Tags",
                    on_click=lambda: ServiceState.set_active_service_tab("Tags"),
                    class_name=rx.cond(
                        ServiceState.active_service_tab == "Tags",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Logs",
                    on_click=lambda: ServiceState.set_active_service_tab("Logs"),
                    class_name=rx.cond(
                        ServiceState.active_service_tab == "Logs",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Audit",
                    on_click=lambda: ServiceState.set_active_service_tab("Audit"),
                    class_name=rx.cond(
                        ServiceState.active_service_tab == "Audit",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                class_name="flex gap-4 border-b",
            ),
            rx.el.div(
                rx.match(
                    ServiceState.active_service_tab,
                    ("Status", service_detail_status_tab()),
                    ("Settings", rx.el.p("Service settings...")),
                    ("Tags", rx.el.p("Service tags...")),
                    ("Logs", rx.el.p("Service logs...")),
                    ("Audit", rx.el.p("Service audit log...")),
                ),
                class_name="py-6",
            ),
        ),
    )


def clusters_services() -> rx.Component:
    return base_layout(
        rx.el.div(
            rx.el.h1(
                "Services",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-3xl font-bold text-gray-800 mb-8",
                    "text-3xl font-bold text-gray-200 mb-8",
                ),
            ),
            rx.el.div(
                rx.cond(
                    ServiceState.selected_service,
                    service_detail_view(),
                    service_list_view(),
                ),
                class_name=CARD_STYLE,
            ),
            class_name="animate-fade-in",
        )
    )