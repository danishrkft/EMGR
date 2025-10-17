import reflex as rx
from app.components.sidebar import sidebar
from app.components.header import header
from app.states.base_state import BaseState
from app.states.auth_state import AuthState


def base_layout(child: rx.Component, require_auth: bool = True) -> rx.Component:
    """A base layout that includes the sidebar, header, and main content."""

    def auth_wrapper(child_component: rx.Component):
        return rx.cond(
            ~require_auth | AuthState.is_authenticated, child_component, rx.fragment()
        )

    main_content_class = rx.cond(
        BaseState.is_sidebar_open,
        "pt-24 pl-72 pr-8 pb-8 transition-all duration-300 w-full",
        "pt-24 pl-24 pr-8 pb-8 transition-all duration-300 w-full",
    )
    return rx.el.div(
        sidebar(),
        header(),
        rx.el.main(auth_wrapper(child_component=child), class_name=main_content_class),
        class_name=rx.cond(
            BaseState.is_light_mode,
            "bg-gray-50 font-['Inter'] min-h-screen",
            "bg-gray-900 font-['Inter'] min-h-screen",
        ),
    )