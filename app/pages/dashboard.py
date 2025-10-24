import reflex as rx
from app.components.dashboard.kpi_card import kpi_card
from app.components.dashboard.charts import (
    chart_card,
    pie_chart_casos,
    bar_chart_ingresos,
    line_chart_exito,
)
from app.components.dashboard.info_cards import (
    proximos_vencimientos_card,
    financial_summary_card,
    critical_alerts_card,
    daily_tasks_card,
    performance_table,
)
from app.states.dashboard_state import DashboardState


def dashboard() -> rx.Component:
    return rx.el.div(
        rx.el.h1(
            "Dashboard Ejecutivo", class_name="text-3xl font-bold text-gray-800 mb-8"
        ),
        rx.el.div(
            rx.foreach(
                DashboardState.kpis,
                lambda kpi: kpi_card(
                    kpi["title"], kpi["value"], kpi["color"], kpi["icon"]
                ),
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(financial_summary_card(), class_name="lg:col-span-2"),
            critical_alerts_card(),
            daily_tasks_card(),
            class_name="grid grid-cols-1 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                proximos_vencimientos_card(),
                performance_table(),
                class_name="space-y-6",
            ),
            rx.el.div(
                chart_card("Casos por Estado", pie_chart_casos()),
                chart_card("Ingresos Mensuales (COP Millones)", bar_chart_ingresos()),
                chart_card("Tasa de Éxito Histórica", line_chart_exito()),
                class_name="space-y-6",
            ),
            class_name="grid grid-cols-1 xl:grid-cols-2 gap-6",
        ),
        class_name="p-8",
    )