import reflex as rx
from app.states.auth_state import AuthState
from app.styles import LOGIN_STYLES
from app.states.base_state import BaseState


def login_form() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Welcome to EMGR",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "text-2xl font-bold text-gray-800",
                        "text-2xl font-bold text-gray-200",
                    ),
                ),
                rx.el.p(
                    "Enter your credentials to access your account",
                    class_name="text-sm text-gray-500",
                ),
                class_name="text-center mb-8",
            ),
            rx.cond(
                AuthState.error_message != "",
                rx.el.div(
                    rx.icon("badge_alert", size=16, class_name="mr-2"),
                    AuthState.error_message,
                    class_name="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-lg relative mb-4 text-sm flex items-center",
                ),
                rx.fragment(),
            ),
            rx.el.div(
                rx.el.label("Username", class_name="text-sm font-medium"),
                rx.el.input(
                    name="username",
                    placeholder="Enter your username",
                    default_value="admin",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "mt-1 w-full p-3 rounded-lg border border-gray-300 bg-gray-50 focus:ring-blue-500 transition-shadow",
                        "mt-1 w-full p-3 rounded-lg border border-gray-600 bg-gray-700 focus:ring-blue-500 transition-shadow",
                    ),
                ),
                class_name="mb-4",
            ),
            rx.el.div(
                rx.el.label("Password", class_name="text-sm font-medium"),
                rx.el.input(
                    name="password",
                    type="password",
                    placeholder="••••••••",
                    default_value="password",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "mt-1 w-full p-3 rounded-lg border border-gray-300 bg-gray-50 focus:ring-blue-500 transition-shadow",
                        "mt-1 w-full p-3 rounded-lg border border-gray-600 bg-gray-700 focus:ring-blue-500 transition-shadow",
                    ),
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.button(
                    "Login",
                    type="submit",
                    class_name="w-full bg-blue-600 text-white p-3 rounded-lg font-semibold hover:bg-blue-700 transition-colors shadow-md hover:shadow-lg",
                ),
                class_name="mb-4",
            ),
            rx.el.div(
                rx.el.a(
                    "Forgot Password?",
                    on_click=lambda: AuthState.show_forgot(True),
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "text-sm font-medium text-blue-600 hover:underline cursor-pointer",
                        "text-sm font-medium text-blue-400 hover:underline cursor-pointer",
                    ),
                ),
                class_name="text-center",
            ),
            class_name="w-full",
        ),
        on_submit=AuthState.login,
    )


def forgot_password_form() -> rx.Component:
    return rx.el.form(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Forgot Password",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "text-2xl font-bold text-gray-800",
                        "text-2xl font-bold text-gray-200",
                    ),
                ),
                rx.el.p(
                    "Enter your email to receive a reset link.",
                    class_name="text-sm text-gray-500",
                ),
                class_name="text-center mb-8",
            ),
            rx.cond(
                AuthState.error_message != "",
                rx.el.div(
                    rx.icon("badge_alert", size=16, class_name="mr-2"),
                    AuthState.error_message,
                    class_name="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded-lg relative mb-4 text-sm flex items-center",
                ),
                rx.fragment(),
            ),
            rx.el.div(
                rx.el.label("Email Address", class_name="text-sm font-medium"),
                rx.el.input(
                    name="email",
                    type="email",
                    placeholder="you@example.com",
                    class_name=rx.cond(
                        BaseState.is_light_mode,
                        "mt-1 w-full p-3 rounded-lg border border-gray-300 bg-gray-50 focus:ring-blue-500 transition-shadow",
                        "mt-1 w-full p-3 rounded-lg border border-gray-600 bg-gray-700 focus:ring-blue-500 transition-shadow",
                    ),
                ),
                class_name="mb-6",
            ),
            rx.el.button(
                "Send Reset Link",
                type="submit",
                class_name="w-full bg-blue-600 text-white p-3 rounded-lg font-semibold hover:bg-blue-700 transition-colors shadow-md hover:shadow-lg",
            ),
            rx.el.a(
                "Back to Login",
                on_click=lambda: AuthState.show_forgot(False),
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "block text-center mt-4 text-sm font-medium text-blue-600 hover:underline cursor-pointer",
                    "block text-center mt-4 text-sm font-medium text-blue-400 hover:underline cursor-pointer",
                ),
            ),
            class_name="w-full",
        ),
        on_submit=AuthState.forgot_password,
    )


def index() -> rx.Component:
    """The login page for the EMGR system."""
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.icon("box", size=48, class_name="text-blue-500 mb-4"),
                rx.cond(
                    AuthState.show_forgot_password, forgot_password_form(), login_form()
                ),
                class_name=rx.cond(
                    BaseState.is_light_mode,
                    "w-full max-w-md p-8 rounded-2xl shadow-xl bg-white",
                    "w-full max-w-md p-8 rounded-2xl shadow-xl bg-gray-800",
                ),
            ),
            class_name=rx.cond(
                BaseState.is_light_mode,
                "min-h-screen flex flex-col items-center justify-center p-4 bg-gray-50 text-gray-800",
                "min-h-screen flex flex-col items-center justify-center p-4 bg-gray-900 text-gray-200",
            ),
        ),
        class_name="font-['Inter']",
    )