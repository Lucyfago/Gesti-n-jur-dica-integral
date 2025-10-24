import reflex as rx
from typing import TypedDict


class Notification(TypedDict):
    id: int
    type: str
    message: str
    read: bool


class BaseState(rx.State):
    sidebar_collapsed: bool = False
    notifications_open: bool = False
    notifications: list[Notification] = [
        {
            "id": 1,
            "type": "audiencia",
            "message": "Audiencia inicial caso 2023-00123 a las 10:00 AM.",
            "read": False,
        },
        {
            "id": 2,
            "type": "vencimiento",
            "message": "Vence término para contestar demanda en caso 2023-00456.",
            "read": False,
        },
        {
            "id": 3,
            "type": "actuacion",
            "message": "Nueva actuación judicial en proceso 2022-00789.",
            "read": True,
        },
    ]

    @rx.var
    def unread_notifications_count(self) -> int:
        return len([n for n in self.notifications if not n["read"]])

    @rx.event
    def toggle_sidebar(self):
        self.sidebar_collapsed = not self.sidebar_collapsed

    @rx.event
    def toggle_notifications(self):
        self.notifications_open = not self.notifications_open

    @rx.event
    def mark_notification_as_read(self, notification_id: int):
        for i, notif in enumerate(self.notifications):
            if notif["id"] == notification_id:
                self.notifications[i]["read"] = True
                break