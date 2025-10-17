import reflex as rx
from app.components.base_layout import base_layout
from app.states.base_state import BaseState
from app.states.host_state import HostState

CARD_STYLE = "bg-white dark:bg-gray-800 rounded-xl shadow-md border border-gray-200 dark:border-gray-700 p-6"
TEXT_COLOR = rx.cond(BaseState.is_light_mode, "text-gray-800", "text-gray-200")
INPUT_STYLE = "w-full p-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-700 focus:ring-2 focus:ring-blue-500"


def add_host_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(rx.icon("plus", size=16), "Add Host")
        ),
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            ),
            rx.radix.primitives.dialog.content(
                rx.radix.primitives.dialog.title(
                    "Add New Host", class_name="text-lg font-bold mb-2"
                ),
                rx.radix.primitives.dialog.description(
                    "Enter the details for the new host.",
                    class_name="text-sm text-gray-500 mb-4",
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label("Hostname", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="hostname",
                            placeholder="e.g. vm-123.abyres.local",
                            class_name=f"mt-1 {INPUT_STYLE}",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label("IP Address", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="ip",
                            placeholder="e.g. 192.168.0.123",
                            class_name=f"mt-1 {INPUT_STYLE}",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label("CPU Cores", class_name="text-sm font-medium"),
                            rx.el.input(
                                name="cpu",
                                type="number",
                                placeholder="e.g. 8",
                                class_name=f"mt-1 {INPUT_STYLE}",
                            ),
                        ),
                        rx.el.div(
                            rx.el.label("RAM (GB)", class_name="text-sm font-medium"),
                            rx.el.input(
                                name="ram",
                                type="number",
                                placeholder="e.g. 32",
                                class_name=f"mt-1 {INPUT_STYLE}",
                            ),
                        ),
                        class_name="grid grid-cols-2 gap-4 mb-4",
                    ),
                    rx.el.div(
                        rx.el.label("Cluster", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="cluster",
                            placeholder="e.g. cluster-1",
                            class_name=f"mt-1 {INPUT_STYLE}",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.radix.primitives.dialog.close(
                            rx.el.button(
                                "Cancel",
                                type="button",
                                class_name="bg-gray-100 text-gray-700 px-4 py-2 rounded-lg hover:bg-gray-200 transition-colors",
                            )
                        ),
                        rx.el.button(
                            "Save Host",
                            type="submit",
                            class_name="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors",
                        ),
                        class_name="flex justify-end gap-3 mt-6",
                    ),
                    on_submit=HostState.add_host,
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white dark:bg-gray-800 rounded-xl shadow-2xl p-6 w-full max-w-md z-50",
            ),
        ),
        open=HostState.show_add_host_modal,
        on_open_change=HostState.toggle_add_host_modal,
    )


def hosts_table() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "Manage Hosts",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-xl font-bold text-gray-800",
                    "text-xl font-bold text-gray-200",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400",
                    ),
                    rx.el.input(
                        placeholder="Search hosts...",
                        on_change=HostState.set_search_query,
                        class_name="pl-10 pr-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 w-64 bg-white dark:bg-gray-800",
                    ),
                    class_name="relative",
                ),
                rx.el.button(
                    rx.icon("refresh-cw"),
                    on_click=HostState.refresh_data,
                    class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700",
                ),
                add_host_modal(),
                class_name="flex items-center gap-4",
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th("Hostname"),
                        rx.el.th("IP"),
                        rx.el.th("CPU"),
                        rx.el.th("RAM"),
                        rx.el.th("Cluster"),
                        rx.el.th("Updated"),
                        rx.el.th("Actions", class_name="text-right"),
                    )
                ),
                rx.el.tbody(
                    rx.foreach(
                        HostState.paginated_hosts,
                        lambda host: rx.el.tr(
                            rx.el.td(
                                rx.el.div(
                                    rx.icon(
                                        "square_check",
                                        size=16,
                                        class_name="text-green-500 mr-2",
                                    ),
                                    rx.el.span(
                                        host["hostname"], class_name="font-semibold"
                                    ),
                                    class_name="flex items-center",
                                )
                            ),
                            rx.el.td(host["ip"]),
                            rx.el.td(f"{host['cpu']} cores"),
                            rx.el.td(
                                rx.el.div(
                                    rx.el.progress(
                                        value=host["ram_used"]
                                        / host["ram_total"]
                                        * 100,
                                        high=80,
                                        class_name="w-24",
                                    ),
                                    rx.el.span(
                                        f"{host['ram_used']}GB / {host['ram_total']}GB",
                                        class_name="text-xs ml-2",
                                    ),
                                    class_name="flex items-center",
                                )
                            ),
                            rx.el.td(host["cluster"]),
                            rx.el.td(host["updated"]),
                            rx.el.td(
                                rx.el.div(
                                    rx.el.button(
                                        rx.icon("pencil"),
                                        class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700",
                                    ),
                                    rx.el.button(
                                        rx.icon("trash-2"),
                                        on_click=lambda: HostState.delete_host(
                                            host["id"]
                                        ),
                                        class_name="p-2 rounded-lg bg-red-100 text-red-600 dark:bg-red-900/50 dark:text-red-400",
                                    ),
                                    class_name="flex justify-end gap-2",
                                )
                            ),
                        ),
                    )
                ),
            ),
            class_name="overflow-x-auto rounded-lg border border-gray-200 dark:border-gray-700",
        ),
        rx.el.div(
            rx.el.p(f"Page {HostState.current_page} of {HostState.total_pages}"),
            rx.el.div(
                rx.el.button(
                    "Previous",
                    on_click=lambda: HostState.set_page(HostState.current_page - 1),
                    disabled=HostState.current_page <= 1,
                ),
                rx.el.button(
                    "Next",
                    on_click=lambda: HostState.set_page(HostState.current_page + 1),
                    disabled=HostState.current_page >= HostState.total_pages,
                ),
                class_name="flex gap-2",
            ),
            class_name="flex items-center justify-between mt-4",
        ),
        class_name=f"{CARD_STYLE} mt-6",
    )


def hosts() -> rx.Component:
    """The main hosts page."""
    return base_layout(
        rx.el.div(
            rx.el.h1(
                "Hosts",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-3xl font-bold text-gray-800 mb-8",
                    "text-3xl font-bold text-gray-200 mb-8",
                ),
            ),
            hosts_table(),
            class_name="animate-fade-in",
        )
    )