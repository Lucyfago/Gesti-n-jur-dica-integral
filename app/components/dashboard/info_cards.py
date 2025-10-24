import reflex as rx
from app.states.dashboard_state import DashboardState


def proximos_vencimientos_card() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Próximos Vencimientos (7 días)",
            class_name="text-lg font-semibold text-gray-800 mb-4",
        ),
        rx.el.ul(
            rx.foreach(
                DashboardState.proximos_vencimientos,
                lambda item: rx.el.li(
                    rx.icon(
                        "flag_triangle_right",
                        class_name="h-4 w-4 text-orange-500 mr-3 shrink-0",
                    ),
                    rx.el.span(item, class_name="text-sm text-gray-600"),
                    class_name="flex items-center py-2 border-b border-gray-100",
                ),
            ),
            class_name="space-y-1",
        ),
        class_name="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-gray-100 h-full",
    )


def financial_summary_card() -> rx.Component:
    summary = DashboardState.financial_summary
    return rx.el.div(
        rx.el.h3(
            "Resumen Financiero (Mensual)",
            class_name="text-lg font-semibold text-gray-800 mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p("Ingresos", class_name="text-sm text-gray-500"),
                rx.el.p(
                    f"${summary['ingresos']:,.0f} COP",
                    class_name="text-xl font-semibold text-green-600",
                ),
                class_name="flex-1",
            ),
            rx.el.div(
                rx.el.p("Gastos", class_name="text-sm text-gray-500"),
                rx.el.p(
                    f"${summary['gastos']:,.0f} COP",
                    class_name="text-xl font-semibold text-red-600",
                ),
                class_name="flex-1",
            ),
            rx.el.div(
                rx.el.p("Utilidad", class_name="text-sm text-gray-500"),
                rx.el.p(
                    f"${summary['utilidad']:,.0f} COP",
                    class_name="text-xl font-semibold text-blue-600",
                ),
                class_name="flex-1",
            ),
            class_name="flex space-x-4 text-center",
        ),
        class_name="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-gray-100",
    )


def critical_alerts_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Alertas Críticas", class_name="text-lg font-semibold text-red-600"
            ),
            rx.el.div(
                rx.cond(
                    DashboardState.critical_alerts.length() > 0,
                    rx.el.span(
                        DashboardState.critical_alerts.length(),
                        class_name="flex h-6 w-6 items-center justify-center rounded-full bg-red-500 text-xs text-white font-bold",
                    ),
                    None,
                )
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.el.ul(
            rx.foreach(
                DashboardState.critical_alerts,
                lambda alert: rx.el.li(
                    rx.icon("gavel", class_name="h-4 w-4 text-red-500 mr-3 shrink-0"),
                    rx.el.div(
                        rx.el.p(alert["case"], class_name="text-sm font-semibold"),
                        rx.el.p(alert["time"], class_name="text-xs text-gray-500"),
                    ),
                    class_name="flex items-center py-2 border-b border-gray-100",
                ),
            )
        ),
        class_name="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-red-100",
    )


def daily_tasks_card() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Tareas del Día", class_name="text-lg font-semibold text-gray-800 mb-4"
        ),
        rx.el.ul(
            rx.foreach(
                DashboardState.daily_tasks,
                lambda task: rx.el.li(
                    rx.el.input(
                        type="checkbox",
                        checked=task["completed"],
                        on_change=lambda: DashboardState.toggle_task(task["id"]),
                        class_name="h-5 w-5 rounded text-teal-600 focus:ring-teal-500 border-gray-300 cursor-pointer",
                    ),
                    rx.el.span(
                        task["description"],
                        class_name=rx.cond(
                            task["completed"],
                            "ml-3 text-sm text-gray-500 line-through",
                            "ml-3 text-sm text-gray-700",
                        ),
                    ),
                    class_name="flex items-center py-2",
                ),
            ),
            class_name="space-y-1",
        ),
        class_name="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-gray-100",
    )


def performance_table() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Métricas de Desempeño",
            class_name="text-lg font-semibold text-gray-800 mb-4",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "Abogado",
                            class_name="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Casos Activos",
                            class_name="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Tasa de Éxito",
                            class_name="px-4 py-2 text-left text-xs font-medium text-gray-500 uppercase",
                        ),
                    )
                ),
                rx.el.tbody(
                    rx.foreach(
                        DashboardState.abogado_performance,
                        lambda abogado: rx.el.tr(
                            rx.el.td(
                                abogado["name"],
                                class_name="px-4 py-3 text-sm text-gray-700 font-medium whitespace-nowrap",
                            ),
                            rx.el.td(
                                abogado["active_cases"],
                                class_name="px-4 py-3 text-sm text-gray-600 whitespace-nowrap",
                            ),
                            rx.el.td(
                                abogado["success_rate"],
                                class_name="px-4 py-3 text-sm text-green-600 font-semibold whitespace-nowrap",
                            ),
                            class_name="border-b border-gray-100 hover:bg-gray-50",
                        ),
                    ),
                    class_name="bg-white",
                ),
                class_name="min-w-full",
            ),
            class_name="overflow-x-auto",
        ),
        class_name="bg-white p-6 rounded-lg shadow hover:shadow-lg transition-shadow duration-300 border border-gray-100",
    )