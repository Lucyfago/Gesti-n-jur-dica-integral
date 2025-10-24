import reflex as rx
from app.states.base_state import BaseState
from app.states.auth_state import AuthState


def notification_icon(type: str) -> rx.Component:
    icon_map = {
        "audiencia": ("gavel", "bg-yellow-100 text-yellow-600"),
        "vencimiento": ("file-clock", "bg-red-100 text-red-600"),
        "actuacion": ("file-check-2", "bg-blue-100 text-blue-600"),
    }
    icon, style = icon_map.get(type, ("bell", "bg-gray-100 text-gray-600"))
    return rx.el.div(
        rx.icon(icon, class_name="h-5 w-5"),
        class_name=f"flex items-center justify-center h-10 w-10 rounded-full {style}",
    )


def notification_item(notification: dict) -> rx.Component:
    return rx.el.div(
        notification_icon(notification["type"]),
        rx.el.div(
            rx.el.p(notification["message"], class_name="text-sm text-gray-700"),
            class_name="ml-3 flex-1",
        ),
        rx.cond(
            ~notification["read"],
            rx.el.div(class_name="h-2 w-2 rounded-full bg-teal-500 ml-3"),
            None,
        ),
        class_name="flex items-center p-3 hover:bg-gray-50 cursor-pointer border-b",
        on_click=BaseState.mark_notification_as_read(notification["id"]),
    )


def notifications_panel() -> rx.Component:
    return rx.cond(
        BaseState.notifications_open,
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    "Notificaciones",
                    class_name="font-semibold text-gray-800 p-4 border-b",
                ),
                rx.el.div(
                    rx.foreach(BaseState.notifications, notification_item),
                    class_name="overflow-y-auto max-h-96",
                ),
                rx.el.div(
                    rx.el.a(
                        "Ver todas",
                        href="#",
                        class_name="text-sm font-medium text-teal-600 hover:underline",
                    ),
                    class_name="text-center p-2 border-t",
                ),
                class_name="absolute top-16 right-0 w-80 bg-white rounded-lg shadow-lg border z-20",
            )
        ),
    )


def header() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.button(
                rx.icon("menu", class_name="h-6 w-6 text-gray-600"),
                on_click=BaseState.toggle_sidebar,
                class_name="p-2 rounded-md hover:bg-gray-100 md:hidden",
            ),
            class_name="flex items-center",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    rx.icon("bell", class_name="h-6 w-6 text-gray-600"),
                    on_click=BaseState.toggle_notifications,
                    class_name="relative p-2 rounded-full hover:bg-gray-100",
                ),
                rx.cond(
                    BaseState.unread_notifications_count > 0,
                    rx.el.span(
                        BaseState.unread_notifications_count,
                        class_name="absolute -top-1 -right-1 flex h-5 w-5 items-center justify-center rounded-full bg-red-500 text-xs text-white",
                    ),
                ),
                notifications_panel(),
                class_name="relative",
            ),
            rx.el.div(class_name="w-px h-8 bg-gray-200 mx-4"),
            rx.el.div(
                rx.el.p(
                    AuthState.username, class_name="text-sm font-semibold text-gray-800"
                ),
                rx.el.p(AuthState.get_role_display, class_name="text-xs text-gray-500"),
                class_name="text-right",
            ),
            rx.image(
                src=f"https://api.dicebear.com/9.x/initials/svg?seed={AuthState.username}",
                class_name="h-10 w-10 rounded-full ml-4",
            ),
            rx.el.button(
                rx.icon("log-out", class_name="h-5 w-5 text-gray-600"),
                on_click=AuthState.logout,
                class_name="ml-4 p-2 rounded-full hover:bg-gray-100",
            ),
            class_name="flex items-center",
        ),
        class_name="flex items-center justify-between h-16 bg-white border-b px-4 shrink-0",
    )