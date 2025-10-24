import reflex as rx
from app.states.base_state import BaseState
from app.states.auth_state import AuthState


def nav_item(icon: str, text: str, href: str, is_active: bool) -> rx.Component:
    return rx.el.a(
        rx.icon(icon, class_name="h-5 w-5"),
        rx.cond(
            ~BaseState.sidebar_collapsed,
            rx.el.span(text, class_name="ml-3 whitespace-nowrap"),
            None,
        ),
        href=href,
        class_name=rx.cond(
            is_active,
            "flex items-center p-3 rounded-lg bg-teal-100 text-teal-700 font-semibold transition-colors duration-200",
            "flex items-center p-3 rounded-lg text-gray-600 hover:bg-gray-100 hover:text-gray-900 transition-colors duration-200",
        ),
    )


def sidebar() -> rx.Component:
    nav_items = [
        {"icon": "layout-dashboard", "text": "Dashboard", "href": "/"},
        {"icon": "file-stack", "text": "Casos", "href": "/casos"},
        {"icon": "calendar-days", "text": "Calendario", "href": "#"},
        {"icon": "users", "text": "Clientes", "href": "#"},
        {"icon": "landmark", "text": "Financiero", "href": "#"},
        {"icon": "file-text", "text": "Documentos", "href": "#"},
    ]
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("scale", class_name="h-8 w-8 text-teal-600"),
                rx.cond(
                    ~BaseState.sidebar_collapsed,
                    rx.el.span(
                        "LexFlow", class_name="ml-3 text-xl font-bold text-gray-800"
                    ),
                    None,
                ),
                class_name="flex items-center h-16 px-4 shrink-0",
            ),
            rx.el.nav(
                rx.foreach(
                    nav_items,
                    lambda item: nav_item(
                        item["icon"],
                        item["text"],
                        item["href"],
                        item["href"] == rx.State.router.page.path,
                    ),
                ),
                class_name="flex-1 space-y-2 p-2",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name=rx.cond(
            BaseState.sidebar_collapsed,
            "w-20 bg-white border-r transition-all duration-300 ease-in-out",
            "w-64 bg-white border-r transition-all duration-300 ease-in-out",
        ),
    )