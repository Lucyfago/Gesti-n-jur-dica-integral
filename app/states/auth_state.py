import reflex as rx
import asyncio
import logging
from enum import Enum
from typing import Optional, TypedDict


class UserRole(Enum):
    SOCIO = "Socio"
    ASOCIADO = "Asociado"
    PRACTICANTE = "Practicante"
    SECRETARIA = "Secretaria"
    CONTADOR = "Contador"


class User(TypedDict):
    password: str
    role: UserRole


class AuthState(rx.State):
    is_authenticated: bool = False
    username: str = ""
    role: Optional[UserRole] = None
    error_message: str = ""
    is_loading: bool = False
    _users: dict[str, User] = {
        "socio@lex.co": {"password": "password", "role": UserRole.SOCIO},
        "asociado@lex.co": {"password": "password", "role": UserRole.ASOCIADO},
        "practicante@lex.co": {"password": "password", "role": UserRole.PRACTICANTE},
        "secretaria@lex.co": {"password": "password", "role": UserRole.SECRETARIA},
        "contador@lex.co": {"password": "password", "role": UserRole.CONTADOR},
    }

    @rx.event
    async def login(self, form_data: dict):
        self.is_loading = True
        yield
        await asyncio.sleep(1)
        email = form_data.get("email")
        password = form_data.get("password")
        user_data = self._users.get(email)
        if user_data and user_data["password"] == password:
            self.is_authenticated = True
            self.username = email
            self.role = user_data["role"]
            self.error_message = ""
            self.is_loading = False
            yield rx.redirect("/")
            return
        else:
            self.error_message = "Credenciales inválidas. Intente de nuevo."
            self.is_loading = False
            yield

    @rx.event
    def logout(self):
        self.is_authenticated = False
        self.username = ""
        self.role = None
        self.error_message = ""
        return rx.redirect("/login")

    @rx.var
    def get_role_display(self) -> str:
        if self.role is None:
            return ""
        if isinstance(self.role, UserRole):
            return self.role.value
        if isinstance(self.role, str):
            try:
                return UserRole(self.role).value
            except ValueError as e:
                logging.exception(f"Error: {e}")
                return self.role
        return ""