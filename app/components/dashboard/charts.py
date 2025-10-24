import reflex as rx
from app.states.dashboard_state import DashboardState


def pie_chart_casos() -> rx.Component:
    return rx.recharts.pie_chart(
        rx.recharts.pie(
            data=DashboardState.casos_por_estado_data,
            data_key="value",
            name_key="name",
            cx="50%",
            cy="50%",
            outer_radius=80,
            label=True,
            stroke="#fff",
            stroke_width=2,
        ),
        rx.recharts.tooltip(),
        width="100%",
        height=300,
    )


def bar_chart_ingresos() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.bar(data_key="ingresos", fill="#14B8A6", radius=[4, 4, 0, 0]),
        rx.recharts.x_axis(data_key="month"),
        rx.recharts.y_axis(),
        rx.recharts.tooltip(),
        data=DashboardState.ingresos_mensuales_data,
        width="100%",
        height=300,
    )


def line_chart_exito() -> rx.Component:
    return rx.recharts.line_chart(
        rx.recharts.cartesian_grid(stroke_dasharray="3 3"),
        rx.recharts.line(
            type="monotone", data_key="tasa", stroke="#14B8A6", stroke_width=2
        ),
        rx.recharts.x_axis(data_key="year"),
        rx.recharts.y_axis(domain=[70, 100]),
        rx.recharts.tooltip(),
        data=DashboardState.tasa_exito_data,
        width="100%",
        height=300,
    )


def chart_card(title: str, chart: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            title, class_name="text-lg font-semibold text-gray-800 mb-4 px-6 pt-4"
        ),
        chart,
        class_name="bg-white p-4 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-gray-100",
    )