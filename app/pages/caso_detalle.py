import reflex as rx
from app.states.casos_state import CasosState
from app.pages.casos import get_estado_badge_color


def get_dias_restantes_color(dias: int) -> str:
    return rx.cond(
        dias < 3,
        "bg-red-100 text-red-800",
        rx.cond(
            dias < 7, "bg-yellow-100 text-yellow-800", "bg-green-100 text-green-800"
        ),
    )


def info_general_card() -> rx.Component:
    return rx.cond(
        CasosState.current_caso,
        rx.el.div(
            rx.el.h3(
                "Información General",
                class_name="text-lg font-semibold mb-4 border-b pb-2",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p("Tipo Proceso:", class_name="font-semibold"),
                    rx.el.p(CasosState.current_caso["tipo_proceso"]),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.el.p("Juzgado:", class_name="font-semibold"),
                    rx.el.p(CasosState.current_caso["juzgado"]),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.el.p("Demandante:", class_name="font-semibold"),
                    rx.el.p(CasosState.current_caso["demandante"]),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.el.p("Demandado:", class_name="font-semibold"),
                    rx.el.p(CasosState.current_caso["demandado"]),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.el.p("Cuantía:", class_name="font-semibold"),
                    rx.el.p(f"${CasosState.current_caso['cuantia']:,.0f} COP"),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.el.p("Fecha Radicación:", class_name="font-semibold"),
                    rx.el.p(CasosState.current_caso["fecha_radicacion"]),
                    class_name="mb-2",
                ),
                rx.el.div(
                    rx.el.p("Abogado Responsable:", class_name="font-semibold"),
                    rx.el.p(CasosState.current_caso["abogado_responsable"]),
                    class_name="mb-2",
                ),
                class_name="text-sm text-gray-700 space-y-2",
            ),
            class_name="bg-white p-6 rounded-lg shadow-sm border",
        ),
    )


def terminos_activos_card() -> rx.Component:
    return rx.cond(
        CasosState.current_caso,
        rx.el.div(
            rx.el.h3(
                "Términos Activos",
                class_name="text-lg font-semibold mb-4 border-b pb-2",
            ),
            rx.foreach(
                CasosState.current_caso["terminos"],
                lambda termino: rx.el.div(
                    rx.el.div(
                        rx.el.p(termino["descripcion"], class_name="font-semibold"),
                        rx.el.span(
                            f"{termino['dias_restantes']} días restantes",
                            class_name=rx.el.span(
                                f"px-2 py-1 text-xs font-bold rounded-full {get_dias_restantes_color(termino['dias_restantes'])}"
                            ),
                        ),
                        class_name="flex justify-between items-center",
                    ),
                    rx.el.p(
                        f"Vence: {termino['fecha_vencimiento']}",
                        class_name="text-xs text-gray-500 mt-1",
                    ),
                    class_name="p-3 bg-gray-50 rounded-md mb-2",
                ),
            ),
            rx.cond(
                CasosState.current_caso["terminos"].length() == 0,
                rx.el.p(
                    "No hay términos activos.",
                    class_name="text-sm text-gray-500 italic",
                ),
            ),
            class_name="bg-white p-6 rounded-lg shadow-sm border",
        ),
    )


def timeline_actuaciones_card() -> rx.Component:
    return rx.cond(
        CasosState.current_caso,
        rx.el.div(
            rx.el.div(
                rx.el.h3("Timeline de Actuaciones", class_name="text-lg font-semibold"),
                rx.el.button(
                    "Agregar Actuación",
                    on_click=CasosState.toggle_actuacion_modal,
                    class_name="px-3 py-1 bg-blue-500 text-white text-xs font-semibold rounded-md hover:bg-blue-600",
                ),
                class_name="flex justify-between items-center mb-4 border-b pb-2",
            ),
            rx.el.div(
                rx.foreach(
                    CasosState.current_caso["actuaciones"],
                    lambda actuacion: rx.el.div(
                        rx.el.div(
                            class_name="absolute w-3 h-3 bg-gray-200 rounded-full mt-1.5 -left-1.5 border border-white"
                        ),
                        rx.el.time(
                            actuacion["fecha"],
                            class_name="mb-1 text-xs font-normal leading-none text-gray-400",
                        ),
                        rx.el.h3(
                            actuacion["tipo"],
                            class_name="text-md font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            actuacion["descripcion"],
                            class_name="text-sm font-normal text-gray-500",
                        ),
                        class_name="relative ml-4 pl-4 border-l border-gray-200",
                    ),
                ),
                class_name="space-y-6",
            ),
            class_name="bg-white p-6 rounded-lg shadow-sm border",
        ),
    )


def acciones_card() -> rx.Component:
    return rx.el.div(
        rx.el.h3("Acciones", class_name="text-lg font-semibold mb-4 border-b pb-2"),
        rx.el.div(
            rx.el.button(
                "Cambiar Estado Procesal",
                on_click=CasosState.toggle_estado_modal,
                class_name="w-full text-left px-4 py-2 bg-gray-100 hover:bg-gray-200 rounded-md",
            ),
            rx.el.button(
                "Agregar Documento",
                class_name="w-full text-left px-4 py-2 bg-gray-100 hover:bg-gray-200 rounded-md mt-2",
            ),
            class_name="flex flex-col",
        ),
        class_name="bg-white p-6 rounded-lg shadow-sm border",
    )


def caso_detalle_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.button(
                    rx.icon("arrow-left", class_name="mr-2"),
                    "Volver a Casos",
                    on_click=rx.redirect("/casos"),
                    class_name="flex items-center px-4 py-2 bg-gray-200 text-gray-800 rounded-lg hover:bg-gray-300 transition",
                ),
                rx.cond(
                    CasosState.current_caso,
                    rx.el.div(
                        rx.el.h1(
                            f"Caso #{CasosState.current_caso['radicado']}",
                            class_name="text-3xl font-bold text-gray-800",
                        ),
                        rx.el.span(
                            CasosState.current_caso["estado_actual"],
                            class_name=rx.el.span(
                                f"px-4 py-2 rounded-full text-md font-semibold {get_estado_badge_color(CasosState.current_caso['estado_actual'])}"
                            ),
                        ),
                        class_name="flex items-center gap-4",
                    ),
                ),
                class_name="flex justify-between items-center mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    info_general_card(),
                    timeline_actuaciones_card(),
                    class_name="space-y-6",
                ),
                rx.el.div(
                    terminos_activos_card(), acciones_card(), class_name="space-y-6"
                ),
                class_name="grid grid-cols-1 lg:grid-cols-2 gap-6",
            ),
        ),
        class_name="p-8",
        on_mount=CasosState.set_current_caso_from_param,
    )