import reflex as rx
from app.states.base_state import BaseState
from app.states.auth_state import AuthState
from app.styles import SIDEBAR_STYLES, ICON_STYLE


def sidebar_item(name: str, href: str, icon: str, is_active: bool) -> rx.Component:
    """A single item in the sidebar."""
    return rx.el.a(
        rx.el.div(
            rx.icon(
                tag=icon,
                class_name=rx.cond(
                    is_active,
                    SIDEBAR_STYLES["light"]["active_icon_color"],
                    SIDEBAR_STYLES["light"]["icon_color"],
                ),
                **ICON_STYLE,
            ),
            rx.el.span(
                name,
                class_name=rx.cond(
                    is_active,
                    SIDEBAR_STYLES["light"]["active_text"],
                    SIDEBAR_STYLES["light"]["text_color"],
                ),
            ),
            class_name=rx.cond(
                is_active,
                f"flex items-center gap-3 px-4 py-2.5 rounded-lg font-semibold {SIDEBAR_STYLES['light']['active_bg']}",
                f"flex items-center gap-3 px-4 py-2.5 rounded-lg font-medium {SIDEBAR_STYLES['light']['hover_bg']}",
            ),
        ),
        href=href,
        on_click=lambda: BaseState.set_active_page(name),
        width="100%",
    )


def sidebar_cluster_submenu() -> rx.Component:
    """Submenu for the 'Clusters' sidebar item."""
    submenu_items = [
        ("Details", "/clusters/details", "layout-template"),
        ("Services", "/clusters/services", "server"),
        ("Object Storage", "/clusters/object-storage", "database"),
    ]
    return rx.el.div(
        rx.foreach(
            submenu_items,
            lambda item: sidebar_item(
                item[0], item[1], item[2], BaseState.active_page == item[0]
            ),
        ),
        class_name="flex flex-col gap-1 pl-8 mt-1",
    )


def sidebar() -> rx.Component:
    """The main sidebar component for navigation."""
    sidebar_items = [
        ("Dashboard", "/dashboard", "layout-dashboard"),
        ("Domains", "/domains", "globe"),
        ("Hosts", "/hosts", "server"),
    ]
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.icon("box", size=32, class_name="text-blue-500"),
                    href="/dashboard",
                ),
                rx.el.h1(
                    "EMGR",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        f"text-2xl font-bold tracking-tighter {SIDEBAR_STYLES['light']['title_color']}",
                        f"text-2xl font-bold tracking-tighter {SIDEBAR_STYLES['dark']['title_color']}",
                    ),
                ),
                class_name="flex items-center gap-3 p-4",
            ),
            rx.el.nav(
                rx.foreach(
                    sidebar_items,
                    lambda item: sidebar_item(
                        item[0], item[1], item[2], BaseState.active_page == item[0]
                    ),
                ),
                sidebar_item(
                    "Clusters",
                    "#",
                    "server-cog",
                    (BaseState.active_page == "Clusters")
                    | (BaseState.active_page == "Details")
                    | (BaseState.active_page == "Services")
                    | (BaseState.active_page == "Object Storage"),
                ),
                rx.cond(
                    (BaseState.active_page == "Clusters")
                    | (BaseState.active_page == "Details")
                    | (BaseState.active_page == "Services")
                    | (BaseState.active_page == "Object Storage"),
                    sidebar_cluster_submenu(),
                    rx.fragment(),
                ),
                class_name="flex flex-col gap-2 p-4",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name=rx.cond(
            BaseState.is_sidebar_open,
            rx.cond(
                BaseState.is_light_mode,
                "h-screen w-64 fixed top-0 left-0 border-r transition-all duration-300 z-30 bg-white border-gray-200",
                "h-screen w-64 fixed top-0 left-0 border-r transition-all duration-300 z-30 bg-gray-900 border-gray-700",
            ),
            rx.cond(
                BaseState.is_light_mode,
                "h-screen w-20 fixed top-0 left-0 border-r transition-all duration-300 z-30 overflow-hidden bg-white border-gray-200",
                "h-screen w-20 fixed top-0 left-0 border-r transition-all duration-300 z-30 overflow-hidden bg-gray-900 border-gray-700",
            ),
        ),
    )