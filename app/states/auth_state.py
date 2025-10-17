import reflex as rx
import asyncio
from typing import Literal


class AuthState(rx.State):
    """Manages authentication, user session."""

    is_authenticated: bool = False
    username: str = "Naaz Premier"
    email: str = "naaz@premier.com"
    user_type: Literal["tenant_user", "domain_user"] = "tenant_user"
    current_tenant: str = "Tenant A"
    error_message: str = ""
    show_forgot_password: bool = False

    @rx.event
    def check_login_status(self):
        if not self.is_authenticated:
            return rx.redirect("/")
        if self.router.page.path == "/":
            return rx.redirect("/dashboard")

    @rx.event
    async def login(self, form_data: dict):
        """Handles the user login process."""
        username = form_data.get("username", "")
        password = form_data.get("password", "")
        if not username or not password:
            self.error_message = "Username and password are required."
            return
        await asyncio.sleep(1)
        if username == "admin" and password == "password":
            self.is_authenticated = True
            self.error_message = ""
            return rx.redirect("/dashboard")
        else:
            self.error_message = "Invalid username or password."

    @rx.event
    def logout(self):
        """Logs the user out and redirects to the login page."""
        self.is_authenticated = False
        return rx.redirect("/")

    @rx.event
    def switch_tenant(self, new_tenant: str):
        """Switches the current tenant for the user."""
        self.current_tenant = new_tenant

    @rx.event
    def show_forgot(self, value: bool):
        """Shows or hides the forgot password form."""
        self.show_forgot_password = value
        self.error_message = ""

    @rx.event
    async def forgot_password(self, form_data: dict):
        """Handles the forgot password submission."""
        email = form_data.get("email", "")
        if not email:
            self.error_message = "Email is required."
            return
        await asyncio.sleep(1.5)
        yield rx.toast.info(f"Password reset link sent to {email}")
        self.show_forgot_password = False
        self.error_message = ""