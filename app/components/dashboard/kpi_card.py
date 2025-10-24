import reflex as rx


def kpi_card(title: str, value: str, color: str, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
            rx.icon(icon, class_name=f"h-6 w-6 {color}"),
            class_name="flex items-center justify-between",
        ),
        rx.el.p(value, class_name=f"text-3xl font-bold {color} mt-2"),
        class_name="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-gray-100",
    )