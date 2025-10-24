import reflex as rx
from app.states.casos_state import CasosState, Caso, EstadoProcesal, TipoProceso
from app.components.casos.modals import new_caso_modal, actuacion_modal, estado_modal


def get_estado_badge_color(estado: str) -> str:
    return rx.match(
        estado,
        (EstadoProcesal.RADICADO.value, "bg-gray-100 text-gray-800"),
        (EstadoProcesal.ADMITIDO.value, "bg-green-100 text-green-800"),
        (EstadoProcesal.CONTESTACION.value, "bg-blue-100 text-blue-800"),
        (EstadoProcesal.PRUEBAS.value, "bg-sky-100 text-sky-800"),
        (EstadoProcesal.ALEGATOS.value, "bg-indigo-100 text-indigo-800"),
        (EstadoProcesal.SENTENCIA_1.value, "bg-orange-100 text-orange-800"),
        (EstadoProcesal.APELACION.value, "bg-yellow-100 text-yellow-800"),
        (EstadoProcesal.SENTENCIA_2.value, "bg-amber-100 text-amber-800"),
        (EstadoProcesal.EJECUTORIADO.value, "bg-emerald-100 text-emerald-800"),
        (EstadoProcesal.ARCHIVO.value, "bg-slate-100 text-slate-800"),
        "bg-gray-100 text-gray-800",
    )


def caso_row(caso: Caso) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            caso["radicado"], class_name="px-4 py-3 text-sm text-gray-600 font-mono"
        ),
        rx.el.td(caso["tipo_proceso"], class_name="px-4 py-3 text-sm"),
        rx.el.td(caso["juzgado"], class_name="px-4 py-3 text-sm max-w-xs truncate"),
        rx.el.td(caso["demandante"], class_name="px-4 py-3 text-sm max-w-xs truncate"),
        rx.el.td(caso["demandado"], class_name="px-4 py-3 text-sm max-w-xs truncate"),
        rx.el.td(f"${caso['cuantia']:,.0f}", class_name="px-4 py-3 text-sm text-right"),
        rx.el.td(
            rx.el.span(
                caso["estado_actual"],
                class_name=rx.el.span(
                    f"px-3 py-1 rounded-full text-xs font-semibold {get_estado_badge_color(caso['estado_actual'])}"
                ),
            ),
            class_name="px-4 py-3",
        ),
        rx.el.td(caso["abogado_responsable"], class_name="px-4 py-3 text-sm"),
        rx.el.td(
            rx.el.button(
                "Ver",
                on_click=rx.redirect(f"/casos/{caso['id']}"),
                class_name="px-3 py-1 bg-teal-500 text-white text-xs font-semibold rounded-md hover:bg-teal-600",
            ),
            class_name="px-4 py-3 text-center",
        ),
        class_name="border-b hover:bg-gray-50 cursor-pointer",
    )


def casos_page() -> rx.Component:
    return rx.el.div(
        new_caso_modal(),
        actuacion_modal(),
        estado_modal(),
        rx.el.div(
            rx.el.h1(
                "Gestión de Casos Judiciales",
                class_name="text-3xl font-bold text-gray-800",
            ),
            rx.el.button(
                rx.icon("plus", class_name="mr-2"),
                "Nuevo Caso",
                on_click=CasosState.toggle_new_caso_modal,
                class_name="flex items-center px-4 py-2 bg-teal-600 text-white rounded-lg shadow hover:bg-teal-700 transition",
            ),
            class_name="flex justify-between items-center mb-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "search",
                    class_name="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400",
                ),
                rx.el.input(
                    placeholder="Buscar por radicado, demandante o demandado...",
                    on_change=CasosState.set_search_query,
                    class_name="pl-10 pr-4 py-2 w-full border rounded-lg bg-white",
                ),
                class_name="relative flex-grow",
            ),
            rx.el.select(
                rx.el.option("Todos los Tipos", value=""),
                rx.foreach(
                    CasosState.tipo_proceso_options,
                    lambda option: rx.el.option(option, value=option),
                ),
                on_change=CasosState.set_filter_tipo_proceso,
                class_name="w-48 p-2 border rounded-lg bg-white",
            ),
            rx.el.select(
                rx.el.option("Todos los Estados", value=""),
                rx.foreach(
                    CasosState.estado_procesal_options,
                    lambda option: rx.el.option(option, value=option),
                ),
                on_change=CasosState.set_filter_estado,
                class_name="w-48 p-2 border rounded-lg bg-white",
            ),
            rx.el.select(
                rx.el.option("Todos los Abogados", value=""),
                rx.el.option("Dr. Ramirez", value="Dr. Ramirez"),
                rx.el.option("Dra. Gomez", value="Dra. Gomez"),
                rx.el.option("Dr. Soto", value="Dr. Soto"),
                on_change=CasosState.set_filter_abogado,
                class_name="w-48 p-2 border rounded-lg bg-white",
            ),
            rx.el.button(
                "Aplicar Filtros",
                on_click=CasosState.apply_filters,
                class_name="px-4 py-2 bg-gray-700 text-white rounded-lg hover:bg-gray-800",
            ),
            class_name="flex items-center gap-4 mb-6",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "Radicado",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Tipo",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Juzgado",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Demandante",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Demandado",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Cuantía (COP)",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Estado",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Abogado",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                        rx.el.th(
                            "Acciones",
                            class_name="px-4 py-3 text-left text-xs font-semibold text-gray-500 uppercase",
                        ),
                    )
                ),
                rx.el.tbody(rx.foreach(CasosState.filtered_casos, caso_row)),
                class_name="w-full",
            ),
            class_name="bg-white rounded-lg shadow overflow-x-auto border",
        ),
        class_name="p-8",
    )