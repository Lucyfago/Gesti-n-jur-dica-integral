import reflex as rx
from app.states.auth_state import AuthState
from app.states.base_state import BaseState
from app.pages.login import login_page
from app.pages.dashboard import dashboard
from app.components.sidebar import sidebar
from app.components.header import header


def protected_page(page_content: rx.Component) -> rx.Component:
    return rx.cond(
        AuthState.is_authenticated,
        rx.el.div(
            sidebar(),
            rx.el.div(
                header(),
                rx.el.main(
                    page_content, class_name="flex-1 overflow-y-auto bg-gray-50"
                ),
                class_name="flex flex-col flex-1 overflow-hidden",
            ),
            class_name="flex h-screen bg-white font-['JetBrains_Mono']",
        ),
        login_page(),
    )


def index() -> rx.Component:
    return protected_page(dashboard())


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
from app.pages.casos import casos_page
from app.pages.caso_detalle import caso_detalle_page

app.add_page(index, route="/")
app.add_page(login_page, route="/login")
app.add_page(casos_page, route="/casos")
app.add_page(caso_detalle_page, route="/casos/[caso_id]")