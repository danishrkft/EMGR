import reflex as rx
from app.components.base_layout import base_layout
from app.states.dashboard_state import DashboardState
from app.states.base_state import BaseState

CARD_STYLE = "bg-white dark:bg-gray-800 rounded-xl shadow-md border border-gray-200 dark:border-gray-700 p-6"


def summary_card(title: str, value: rx.Var, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, size=24),
            class_name="p-3 rounded-full bg-blue-100 dark:bg-blue-900 text-blue-500",
        ),
        rx.el.div(
            rx.el.p(
                title, class_name="text-sm font-medium text-gray-500 dark:text-gray-400"
            ),
            rx.el.p(
                value, class_name="text-2xl font-bold text-gray-800 dark:text-gray-200"
            ),
        ),
        class_name="flex items-center gap-4",
    )


def chart_card(title: str, chart: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            title,
            class_name="text-lg font-semibold text-gray-800 dark:text-gray-200 mb-4",
        ),
        chart,
        class_name=CARD_STYLE,
    )


def row_1() -> rx.Component:
    return rx.el.div(
        summary_card(
            "Tenant Users",
            f"{DashboardState.tenant_admins} Admins / {DashboardState.tenant_members} Members",
            "users",
        ),
        summary_card(
            "Hosts Running",
            f"{DashboardState.hosts_running}/{DashboardState.hosts_total}",
            "server",
        ),
        summary_card(
            "Clusters Running",
            f"{DashboardState.clusters_running}/{DashboardState.clusters_total}",
            "server-cog",
        ),
        class_name=f"grid md:grid-cols-3 gap-6 {CARD_STYLE}",
    )


def row_2() -> rx.Component:
    cpu_chart = rx.recharts.line_chart(
        rx.recharts.line(data_key="value", type_="monotone", stroke="#2563eb"),
        rx.recharts.x_axis(data_key="time", hide=True),
        rx.recharts.y_axis(domain=[0, 100], hide=True),
        data=DashboardState.cpu_usage_data,
        height=100,
    )
    memory_chart = rx.recharts.line_chart(
        rx.recharts.line(data_key="value", type_="monotone", stroke="#16a34a"),
        rx.recharts.x_axis(data_key="time", hide=True),
        rx.recharts.y_axis(domain=[0, 100], hide=True),
        data=DashboardState.memory_usage_data,
        height=100,
    )
    return rx.el.div(
        rx.el.h2(
            "Host Metrics",
            class_name="text-xl font-bold text-gray-800 dark:text-gray-200 col-span-3",
        ),
        rx.el.div(
            summary_card(
                DashboardState.host_hostname,
                f"{DashboardState.host_ip} | {DashboardState.host_os}",
                "monitor-smartphone",
            ),
            class_name=CARD_STYLE,
        ),
        chart_card(
            f"CPU: {DashboardState.host_cpu_cores} Cores @ {DashboardState.host_cpu_speed}GHz",
            cpu_chart,
        ),
        chart_card(f"Memory: {DashboardState.host_memory_gb}GB", memory_chart),
        class_name="grid md:grid-cols-3 gap-6 mt-6",
    )


def row_3() -> rx.Component:
    network_chart = rx.recharts.area_chart(
        rx.recharts.area(
            data_key="value",
            type_="monotone",
            stroke="#db2777",
            fill="#db2777",
            fill_opacity=0.3,
        ),
        rx.recharts.x_axis(data_key="time", hide=True),
        rx.recharts.y_axis(hide=True),
        data=DashboardState.network_io_data,
        height=100,
    )
    storage_chart = rx.recharts.pie_chart(
        rx.recharts.pie(
            data=DashboardState.storage_data,
            data_key="value",
            inner_radius=40,
            outer_radius=60,
            padding_angle=5,
        ),
        rx.recharts.tooltip(),
        height=150,
    )
    return rx.el.div(
        chart_card("Network I/O (MB/s)", network_chart),
        chart_card(
            f"Storage: {DashboardState.storage_used_gb}GB / {DashboardState.storage_total_gb}GB",
            storage_chart,
        ),
        chart_card(
            "Uptime",
            rx.el.p(
                f"{DashboardState.uptime_hours}h {DashboardState.uptime_minutes}m",
                class_name="text-4xl font-bold text-gray-800 dark:text-gray-200 text-center pt-8",
            ),
        ),
        class_name="grid md:grid-cols-3 gap-6 mt-6",
    )


def row_4() -> rx.Component:
    cluster_perf_chart = rx.recharts.line_chart(
        rx.recharts.line(data_key="cpu", stroke="#2563eb", name="CPU %"),
        rx.recharts.line(data_key="memory", stroke="#16a34a", name="Memory %"),
        rx.recharts.line(data_key="disk", stroke="#ca8a04", name="Disk %"),
        rx.recharts.x_axis(data_key="time"),
        rx.recharts.y_axis(),
        rx.recharts.tooltip(),
        rx.recharts.legend(),
        data=DashboardState.cluster_performance_data,
        height=200,
    )
    utilization_chart = rx.recharts.bar_chart(
        rx.recharts.x_axis(data_key="name"),
        rx.recharts.y_axis(),
        rx.recharts.bar(data_key="value", fill="#2563eb"),
        data=DashboardState.cluster_resource_utilization,
        height=200,
    )
    return rx.el.div(
        rx.el.h2(
            "Cluster Metrics",
            class_name="text-xl font-bold text-gray-800 dark:text-gray-200 col-span-1 md:col-span-3",
        ),
        chart_card("Cluster Performance", cluster_perf_chart),
        chart_card("Resource Utilization", utilization_chart),
        rx.el.div(
            rx.el.h3(
                "Recent Cluster Events",
                class_name="text-lg font-semibold text-gray-800 dark:text-gray-200 mb-4",
            ),
            rx.foreach(
                DashboardState.cluster_recent_events,
                lambda event: rx.el.div(
                    rx.el.p(
                        f"{event['timestamp']} - {event['action']}",
                        class_name="font-semibold text-sm",
                    ),
                    rx.el.p(
                        f"{event['details']} by {event['user']}",
                        class_name="text-xs text-gray-500",
                    ),
                    class_name="border-b dark:border-gray-700 py-2",
                ),
            ),
            class_name=f"{CARD_STYLE} md:col-span-2 lg:col-span-1",
        ),
        class_name="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mt-6",
    )


def dashboard() -> rx.Component:
    """The main dashboard page."""
    return base_layout(
        rx.el.div(
            rx.el.h1(
                "Dashboard",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-3xl font-bold text-gray-800 dark:text-gray-200 mb-8",
                    "text-3xl font-bold text-gray-800 dark:text-gray-200 mb-8",
                ),
            ),
            rx.el.div(
                row_1(), row_2(), row_3(), row_4(), class_name="flex flex-col gap-6"
            ),
            class_name="animate-fade-in",
        )
    )