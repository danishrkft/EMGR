import reflex as rx
from app.components.base_layout import base_layout
from app.states.base_state import BaseState
from app.states.domain_state import DomainState

CARD_STYLE = "bg-white dark:bg-gray-800 rounded-xl shadow-md border border-gray-200 dark:border-gray-700 p-6"
TEXT_COLOR = rx.cond(BaseState.is_light_mode, "text-gray-800", "text-gray-200")
INPUT_STYLE = "w-full p-2 rounded-lg border border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-700 focus:ring-2 focus:ring-blue-500"


def summary_card(title: str, value: rx.Var, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, size=24, class_name="text-blue-500"),
            class_name="p-3 bg-blue-100 dark:bg-blue-900 rounded-full",
        ),
        rx.el.div(
            rx.el.p(
                title, class_name="text-sm font-medium text-gray-500 dark:text-gray-400"
            ),
            rx.el.p(
                value,
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-2xl font-bold text-gray-800",
                    "text-2xl font-bold text-gray-200",
                ),
            ),
        ),
        class_name=f"flex items-center gap-4 {CARD_STYLE}",
    )


def add_domain_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(
            rx.el.button(rx.icon("plus", size=16), "Add Domain")
        ),
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            ),
            rx.radix.primitives.dialog.content(
                rx.radix.primitives.dialog.title(
                    "Add New Domain", class_name="text-lg font-bold mb-2"
                ),
                rx.radix.primitives.dialog.description(
                    "Enter the details for the new domain.",
                    class_name="text-sm text-gray-500 mb-4",
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label("Title", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="title",
                            placeholder="e.g. Premier Inc.",
                            class_name=f"mt-1 {INPUT_STYLE}",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label("Name", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="name",
                            placeholder="e.g. premier.com",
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
                            "Save",
                            type="submit",
                            class_name="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors",
                        ),
                        class_name="flex justify-end gap-3 mt-6",
                    ),
                    on_submit=DomainState.add_domain,
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white dark:bg-gray-800 rounded-xl shadow-2xl p-6 w-full max-w-md z-50",
            ),
        ),
        open=DomainState.show_add_domain_modal,
        on_open_change=DomainState.toggle_add_domain_modal,
    )


def manage_domains_table() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "Manage Domains",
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
                        placeholder="Search domains...",
                        on_change=DomainState.set_search_query,
                        class_name="pl-10 pr-4 py-2 rounded-lg border border-gray-300 dark:border-gray-600 w-64 bg-white dark:bg-gray-800",
                    ),
                    class_name="relative",
                ),
                add_domain_modal(),
                class_name="flex items-center gap-4",
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th("Title"),
                        rx.el.th("Name"),
                        rx.el.th("Actions", class_name="text-right"),
                    )
                ),
                rx.el.tbody(
                    rx.foreach(
                        DomainState.paginated_domains,
                        lambda domain: rx.el.tr(
                            rx.el.td(
                                rx.el.a(
                                    domain["title"],
                                    on_click=lambda: DomainState.select_domain(domain),
                                    class_name="font-semibold hover:underline cursor-pointer",
                                )
                            ),
                            rx.el.td(domain["name"]),
                            rx.el.td(
                                rx.el.div(
                                    rx.el.button(
                                        rx.icon("pencil"),
                                        class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700",
                                    ),
                                    rx.el.button(
                                        rx.icon("trash-2"),
                                        on_click=lambda: DomainState.delete_domain(
                                            domain["id"]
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
            rx.el.p(f"Page {DomainState.current_page} of {DomainState.total_pages}"),
            rx.el.div(
                rx.el.button(
                    "Previous",
                    on_click=lambda: DomainState.set_page(DomainState.current_page - 1),
                    disabled=DomainState.current_page <= 1,
                ),
                rx.el.button(
                    "Next",
                    on_click=lambda: DomainState.set_page(DomainState.current_page + 1),
                    disabled=DomainState.current_page >= DomainState.total_pages,
                ),
                class_name="flex gap-2",
            ),
            class_name="flex items-center justify-between mt-4",
        ),
        class_name=f"{CARD_STYLE} mt-6",
    )


def domain_detail_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    rx.icon("arrow-left"),
                    "Back to Domains",
                    on_click=DomainState.deselect_domain,
                    class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700 flex items-center gap-2",
                ),
                rx.el.h2(
                    f"Domain: {DomainState.selected_domain['title']}",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "text-2xl font-bold text-gray-800",
                        "text-2xl font-bold text-gray-200",
                    ),
                ),
            ),
            class_name="flex items-center gap-4 mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    "Settings",
                    on_click=lambda: DomainState.set_active_domain_tab("Settings"),
                    class_name=rx.cond(
                        DomainState.active_domain_tab == "Settings",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "SSO",
                    on_click=lambda: DomainState.set_active_domain_tab("SSO"),
                    class_name=rx.cond(
                        DomainState.active_domain_tab == "SSO",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Users",
                    on_click=lambda: DomainState.set_active_domain_tab("Users"),
                    class_name=rx.cond(
                        DomainState.active_domain_tab == "Users",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Tenants",
                    on_click=lambda: DomainState.set_active_domain_tab("Tenants"),
                    class_name=rx.cond(
                        DomainState.active_domain_tab == "Tenants",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                rx.el.button(
                    "Audit",
                    on_click=lambda: DomainState.set_active_domain_tab("Audit"),
                    class_name=rx.cond(
                        DomainState.active_domain_tab == "Audit",
                        "border-b-2 border-blue-500 text-blue-500",
                        "text-gray-500",
                    ),
                ),
                class_name="flex gap-4 border-b",
            ),
            rx.el.div(
                rx.match(
                    DomainState.active_domain_tab,
                    ("Settings", domain_settings_tab()),
                    ("SSO", domain_sso_tab()),
                    ("Users", domain_users_tab()),
                    ("Tenants", rx.el.p("Tenants management coming soon...")),
                    ("Audit", rx.el.p("Audit log coming soon...")),
                ),
                class_name="py-4",
            ),
        ),
        class_name=CARD_STYLE,
    )


def domain_settings_tab() -> rx.Component:
    return rx.el.form(
        rx.el.h3(
            "General Settings",
            class_name=rx.cond(
                BaseState.is_light_mode,
                "text-lg font-semibold text-gray-800",
                "text-lg font-semibold text-gray-200",
            ),
        ),
        rx.el.div(
            rx.el.label("Domain Title", class_name="text-sm font-medium"),
            rx.el.input(
                name="title",
                default_value=DomainState.selected_domain["title"],
                class_name=f"mt-1 {INPUT_STYLE}",
            ),
            class_name="my-4",
        ),
        rx.el.button("Save Changes", type="submit"),
        on_submit=DomainState.update_domain_settings,
    )


def domain_sso_tab() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Single Sign-On (SSO)",
            class_name="text-lg font-semibold "
            + rx.cond(BaseState.is_light_mode, "text-gray-800", "text-gray-200"),
        ),
        rx.el.div(
            rx.el.label("Discovery URL", class_name="text-sm font-medium"),
            rx.el.input(
                placeholder="https://.../.well-known/openid-configuration",
                class_name="mt-1 " + INPUT_STYLE,
            ),
            class_name="my-4",
        ),
        rx.el.div(
            rx.el.label("Client ID", class_name="text-sm font-medium"),
            rx.el.input(
                placeholder="Enter Client ID", class_name="mt-1 " + INPUT_STYLE
            ),
            class_name="my-4",
        ),
        rx.el.div(
            rx.el.label("Client Secret", class_name="text-sm font-medium"),
            rx.el.input(
                type="password",
                placeholder="Enter Client Secret",
                class_name="mt-1 " + INPUT_STYLE,
            ),
            class_name="my-4",
        ),
        rx.el.button("Save SSO Configuration"),
    )


def add_user_modal() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.trigger(rx.el.button("Add User")),
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            ),
            rx.radix.primitives.dialog.content(
                rx.radix.primitives.dialog.title(
                    "Add User to Domain", class_name="text-lg font-bold mb-2"
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label("Email Address", class_name="text-sm font-medium"),
                        rx.el.input(
                            name="email",
                            type="email",
                            placeholder="user@example.com",
                            class_name=f"mt-1 {INPUT_STYLE}",
                        ),
                        class_name="my-4",
                    ),
                    rx.el.div(
                        rx.el.label("Role", class_name="text-sm font-medium"),
                        rx.el.select(
                            ["Member", "Admin"],
                            name="role",
                            default_value="Member",
                            class_name=f"mt-1 {INPUT_STYLE}",
                        ),
                        class_name="my-4",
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
                            "Add User",
                            type="submit",
                            class_name="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors",
                        ),
                        class_name="flex justify-end gap-3 mt-6",
                    ),
                    on_submit=DomainState.add_user,
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white dark:bg-gray-800 rounded-xl shadow-2xl p-6 w-full max-w-md z-50",
            ),
        ),
        open=DomainState.show_add_user_modal,
        on_open_change=DomainState.toggle_add_user_modal,
    )


def domain_users_tab() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(),
            rx.el.div(
                rx.el.input(
                    placeholder="Search users...",
                    class_name=INPUT_STYLE.replace("w-full", "w-64"),
                ),
                rx.el.button(
                    "Filters", class_name="p-2 rounded-lg bg-gray-200 dark:bg-gray-700"
                ),
                add_user_modal(),
                class_name="flex items-center gap-4",
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    rx.el.th("Name"),
                    rx.el.th("Email"),
                    rx.el.th("Role"),
                    rx.el.th("Tenants"),
                )
            ),
            rx.el.tbody(
                rx.foreach(
                    DomainState.domain_users,
                    lambda user: rx.el.tr(
                        rx.el.td(user["name"], class_name="font-semibold"),
                        rx.el.td(user["email"]),
                        rx.el.td(
                            rx.el.span(
                                user["role"],
                                class_name=rx.cond(
                                    user["role"] == "Admin",
                                    "px-2 py-1 text-xs font-semibold rounded-full bg-red-100 text-red-800",
                                    "px-2 py-1 text-xs font-semibold rounded-full bg-blue-100 text-blue-800",
                                ),
                            )
                        ),
                        rx.el.td(user["tenants"].join(", ")),
                    ),
                )
            ),
        ),
    )


def domains() -> rx.Component:
    """The main domains page, showing either list or detail view."""
    return base_layout(
        rx.el.div(
            rx.el.h1(
                "Domains",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-3xl font-bold text-gray-800 mb-8",
                    "text-3xl font-bold text-gray-200 mb-8",
                ),
            ),
            rx.cond(
                DomainState.selected_domain,
                domain_detail_view(),
                rx.el.div(
                    rx.el.div(
                        summary_card("Domains", DomainState.domains_count, "globe"),
                        summary_card(
                            "Tenants", DomainState.tenants_count, "building-2"
                        ),
                        summary_card("Users", DomainState.users_count, "users"),
                        class_name="grid md:grid-cols-3 gap-6",
                    ),
                    manage_domains_table(),
                    class_name="flex flex-col gap-6",
                ),
            ),
            class_name="animate-fade-in",
        )
    )