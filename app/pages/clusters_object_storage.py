import reflex as rx
from app.components.base_layout import base_layout
from app.states.base_state import BaseState

TEXT_COLOR = rx.cond(BaseState.is_light_mode, "text-gray-800", "text-gray-200")


def clusters_object_storage() -> rx.Component:
    return base_layout(
        rx.el.div(
            rx.el.h1(
                "Object Storage",
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "text-3xl font-bold text-gray-800 mb-8",
                    "text-3xl font-bold text-gray-200 mb-8",
                ),
            ),
            rx.el.p("Object storage management coming soon..."),
            class_name="animate-fade-in",
        )
    )