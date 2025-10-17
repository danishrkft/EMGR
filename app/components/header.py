import reflex as rx
from app.states.base_state import BaseState
from app.states.auth_state import AuthState
from app.styles import HEADER_STYLES, BASE_BUTTON_STYLE, DROPDOWN_STYLES, ICON_STYLE


def notification_item(notification: rx.Var[dict]) -> rx.Component:
    """A single notification item in the dropdown."""
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.cond(
                    notification["read"],
                    rx.fragment(),
                    rx.el.span(class_name="w-2 h-2 rounded-full bg-blue-500"),
                ),
                class_name="absolute left-0 top-1/2 -translate-y-1/2",
            ),
            rx.el.p(notification["title"], class_name="font-semibold text-sm"),
            rx.el.p(
                notification["description"],
                class_name="text-xs text-gray-500 dark:text-gray-400",
            ),
            rx.el.p(
                notification["time"],
                class_name="text-xs text-gray-400 dark:text-gray-500 mt-1",
            ),
            class_name="relative pl-4",
        ),
        class_name="p-3 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg cursor-pointer",
        on_click=lambda: BaseState.mark_notification_as_read(notification["id"]),
    )


def notifications_dropdown() -> rx.Component:
    """Dropdown for displaying notifications."""
    styles = rx.cond(
        BaseState.is_light_mode, DROPDOWN_STYLES["light"], DROPDOWN_STYLES["dark"]
    )
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Notifications", class_name="font-bold p-3 border-b border-inherit"
                ),
                rx.el.div(
                    rx.foreach(BaseState.notifications, notification_item),
                    class_name="p-2 max-h-80 overflow-y-auto",
                ),
                rx.el.a(
                    "View all notifications",
                    href="#",
                    class_name="block text-center p-3 border-t border-inherit text-blue-500 font-semibold text-sm hover:bg-gray-50 dark:hover:bg-gray-700/50",
                ),
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    f"bg-white border-gray-200 text-gray-700 absolute top-12 right-0 w-80 rounded-xl shadow-lg border",
                    f"bg-gray-800 border-gray-700 text-gray-300 absolute top-12 right-0 w-80 rounded-xl shadow-lg border",
                ),
            )
        ),
        rx.cond(
            BaseState.show_notifications,
            rx.el.div(
                on_click=BaseState.toggle_notifications, class_name="fixed inset-0 z-0"
            ),
            rx.fragment(),
        ),
        class_name="absolute z-10",
    )


def profile_dropdown() -> rx.Component:
    """Dropdown for user profile actions."""
    user_type_color = rx.cond(
        AuthState.user_type == "tenant_user",
        "bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-300",
        "bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-300",
    )
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(AuthState.username, class_name="font-semibold text-sm"),
                    rx.el.p(
                        AuthState.email,
                        class_name="text-xs text-gray-500 dark:text-gray-400",
                    ),
                ),
                rx.el.span(
                    AuthState.user_type.replace("_", " ").title(),
                    class_name=user_type_color
                    + " px-2 py-0.5 rounded-full text-xs font-medium",
                ),
                class_name="flex items-center justify-between p-3 border-b border-inherit",
            ),
            rx.el.div(
                rx.el.p(
                    "Switch Tenant",
                    class_name="px-3 py-2 text-xs font-semibold text-gray-500 dark:text-gray-400",
                ),
                rx.el.select(
                    ["Tenant A", "Tenant B"],
                    default_value=AuthState.current_tenant,
                    on_change=AuthState.switch_tenant,
                    class_name="w-full text-sm p-2 rounded-md bg-gray-100 dark:bg-gray-700 border-none focus:ring-2 focus:ring-blue-500",
                ),
                class_name="p-2",
            ),
            rx.el.div(
                rx.el.a(
                    "Log out",
                    on_click=AuthState.logout,
                    class_name="block w-full text-left px-3 py-2 text-sm hover:bg-gray-100 dark:hover:bg-gray-700 rounded-md cursor-pointer",
                ),
                class_name="p-2 border-t border-inherit",
            ),
            class_name=rx.cond(
                BaseState.is_light_mode,
                "bg-white border-gray-200 text-gray-700 absolute top-12 right-0 w-64 rounded-xl shadow-lg border",
                "bg-gray-800 border-gray-700 text-gray-300 absolute top-12 right-0 w-64 rounded-xl shadow-lg border",
            ),
        ),
        rx.cond(
            BaseState.show_profile,
            rx.el.div(
                on_click=BaseState.toggle_profile, class_name="fixed inset-0 z-0"
            ),
            rx.fragment(),
        ),
        class_name="absolute z-10",
    )


def header() -> rx.Component:
    """The main header component."""
    header_style = rx.cond(
        BaseState.is_sidebar_open,
        rx.cond(
            BaseState.is_light_mode,
            "fixed top-0 left-64 right-0 px-6 py-3 border-b backdrop-blur-sm transition-all duration-300 z-20 bg-gray-50/80 border-gray-200",
            "fixed top-0 left-64 right-0 px-6 py-3 border-b backdrop-blur-sm transition-all duration-300 z-20 bg-gray-900/80 border-gray-700",
        ),
        rx.cond(
            BaseState.is_light_mode,
            "fixed top-0 left-20 right-0 px-6 py-3 border-b backdrop-blur-sm transition-all duration-300 z-20 bg-gray-50/80 border-gray-200",
            "fixed top-0 left-20 right-0 px-6 py-3 border-b backdrop-blur-sm transition-all duration-300 z-20 bg-gray-900/80 border-gray-700",
        ),
    )
    return rx.el.header(
        rx.el.div(
            rx.el.button(
                rx.icon("menu", **ICON_STYLE),
                on_click=BaseState.toggle_sidebar,
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    f"{BASE_BUTTON_STYLE} {HEADER_STYLES['light']['hover_bg']}",
                    f"{BASE_BUTTON_STYLE} {HEADER_STYLES['dark']['hover_bg']}",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("search", **ICON_STYLE, class_name="text-gray-400"),
                    rx.el.input(
                        placeholder="Search...",
                        class_name="bg-transparent focus:outline-none w-full ml-2",
                    ),
                    class_name="flex items-center bg-gray-100 dark:bg-gray-800 px-4 py-2 rounded-lg w-64",
                ),
                class_name="flex-grow flex justify-center",
            ),
            rx.el.div(
                rx.el.button(
                    rx.cond(
                        BaseState.is_light_mode,
                        rx.icon("moon", **ICON_STYLE),
                        rx.icon("sun", **ICON_STYLE),
                    ),
                    on_click=BaseState.toggle_theme,
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        f"{BASE_BUTTON_STYLE} {HEADER_STYLES['light']['hover_bg']}",
                        f"{BASE_BUTTON_STYLE} {HEADER_STYLES['dark']['hover_bg']}",
                    ),
                ),
                rx.el.button(
                    rx.icon("circle_plus", **ICON_STYLE),
                    on_click=BaseState.toggle_help,
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        f"{BASE_BUTTON_STYLE} {HEADER_STYLES['light']['hover_bg']}",
                        f"{BASE_BUTTON_STYLE} {HEADER_STYLES['dark']['hover_bg']}",
                    ),
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("bell", **ICON_STYLE),
                        rx.cond(
                            BaseState.unread_notifications_count > 0,
                            rx.el.span(
                                BaseState.unread_notifications_count,
                                class_name="absolute top-0 right-0 -mt-1 -mr-1 px-1.5 py-0.5 bg-red-500 text-white text-xs rounded-full",
                            ),
                            rx.fragment(),
                        ),
                        on_click=BaseState.toggle_notifications,
                        class_name=rx.cond(
                            BaseState.is_light_mode,
                            f"relative {BASE_BUTTON_STYLE} {HEADER_STYLES['light']['hover_bg']}",
                            f"relative {BASE_BUTTON_STYLE} {HEADER_STYLES['dark']['hover_bg']}",
                        ),
                    ),
                    rx.cond(
                        BaseState.show_notifications,
                        notifications_dropdown(),
                        rx.fragment(),
                    ),
                    class_name="relative",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.image(
                            src=f"https://api.dicebear.com/9.x/initials/svg?seed={AuthState.username}",
                            class_name="w-8 h-8 rounded-full",
                        ),
                        on_click=BaseState.toggle_profile,
                        class_name="p-1 rounded-full hover:bg-gray-200 dark:hover:bg-gray-700",
                    ),
                    rx.cond(BaseState.show_profile, profile_dropdown(), rx.fragment()),
                    class_name="relative",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-center justify-between w-full",
        ),
        class_name=header_style,
    )