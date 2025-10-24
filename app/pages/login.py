import reflex as rx
from app.states.auth_state import AuthState


def login_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("scale", class_name="h-12 w-12 text-teal-600"),
                rx.el.h2("LexFlow", class_name="mt-4 text-3xl font-bold text-gray-900"),
                rx.el.p(
                    "Bienvenido a su plataforma de gestión jurídica",
                    class_name="mt-2 text-sm text-gray-600",
                ),
                class_name="text-center",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label(
                        "Correo Electrónico",
                        class_name="block text-sm font-medium text-gray-700",
                    ),
                    rx.el.input(
                        type="email",
                        name="email",
                        placeholder="socio@lex.co",
                        class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm placeholder-gray-400 focus:outline-none focus:ring-teal-500 focus:border-teal-500 sm:text-sm",
                    ),
                    class_name="space-y-1",
                ),
                rx.el.div(
                    rx.el.label(
                        "Contraseña",
                        class_name="block text-sm font-medium text-gray-700",
                    ),
                    rx.el.input(
                        type="password",
                        name="password",
                        placeholder="••••••••",
                        class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm placeholder-gray-400 focus:outline-none focus:ring-teal-500 focus:border-teal-500 sm:text-sm",
                    ),
                    class_name="space-y-1",
                ),
                rx.cond(
                    AuthState.error_message != "",
                    rx.el.div(
                        rx.icon("badge_alert", class_name="h-5 w-5 text-red-500 mr-2"),
                        rx.el.p(
                            AuthState.error_message, class_name="text-sm text-red-600"
                        ),
                        class_name="flex items-center bg-red-50 p-3 rounded-md mt-4",
                    ),
                ),
                rx.el.button(
                    rx.cond(
                        AuthState.is_loading,
                        rx.spinner(class_name="h-5 w-5 text-white"),
                        rx.el.span("Iniciar Sesión"),
                    ),
                    type="submit",
                    class_name="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-teal-600 hover:bg-teal-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-teal-500 mt-6 h-10 items-center",
                ),
                class_name="mt-8 space-y-6",
                on_submit=AuthState.login,
                reset_on_submit=False,
            ),
            class_name="w-full max-w-md p-8 space-y-8 bg-white rounded-lg shadow-lg",
        ),
        class_name="flex items-center justify-center min-h-screen bg-gray-50 font-['JetBrains_Mono']",
    )