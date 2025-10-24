import reflex as rx
from app.states.casos_state import CasosState, TipoProceso, EstadoProcesal


def new_caso_modal() -> rx.Component:
    return rx.el.div(
        rx.cond(
            CasosState.show_new_caso_modal,
            rx.el.div(
                rx.el.div(
                    class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40",
                    on_click=CasosState.toggle_new_caso_modal,
                ),
                rx.el.div(
                    rx.el.h3(
                        "Radicar Nuevo Caso",
                        class_name="text-xl font-semibold text-gray-800 mb-6",
                    ),
                    rx.el.form(
                        rx.el.div(
                            rx.el.label(
                                "Número de Radicado (23 dígitos)",
                                class_name="text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                name="radicado",
                                placeholder="11001310300120240012300",
                                pattern="[0-9]{23}",
                                required=True,
                                class_name="w-full p-2 border rounded-md",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.label(
                                    "Tipo de Proceso",
                                    class_name="text-sm font-medium text-gray-700 mb-1",
                                ),
                                rx.el.select(
                                    rx.foreach(
                                        CasosState.tipo_proceso_options,
                                        lambda option: rx.el.option(
                                            option, value=option
                                        ),
                                    ),
                                    name="tipo_proceso",
                                    required=True,
                                    class_name="w-full p-2 border rounded-md bg-white",
                                ),
                                class_name="flex-1",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Abogado Responsable",
                                    class_name="text-sm font-medium text-gray-700 mb-1",
                                ),
                                rx.el.select(
                                    rx.el.option("Dr. Ramirez", value="Dr. Ramirez"),
                                    rx.el.option("Dra. Gomez", value="Dra. Gomez"),
                                    rx.el.option("Dr. Soto", value="Dr. Soto"),
                                    name="abogado_responsable",
                                    required=True,
                                    class_name="w-full p-2 border rounded-md bg-white",
                                ),
                                class_name="flex-1",
                            ),
                            class_name="flex gap-4 mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Juzgado o Despacho",
                                class_name="text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                name="juzgado",
                                placeholder="Juzgado 1 Civil del Circuito de Bogotá",
                                required=True,
                                class_name="w-full p-2 border rounded-md",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.label(
                                    "Demandante",
                                    class_name="text-sm font-medium text-gray-700 mb-1",
                                ),
                                rx.el.input(
                                    name="demandante",
                                    required=True,
                                    class_name="w-full p-2 border rounded-md",
                                ),
                                class_name="flex-1",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Demandado",
                                    class_name="text-sm font-medium text-gray-700 mb-1",
                                ),
                                rx.el.input(
                                    name="demandado",
                                    required=True,
                                    class_name="w-full p-2 border rounded-md",
                                ),
                                class_name="flex-1",
                            ),
                            class_name="flex gap-4 mb-4",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.label(
                                    "Cuantía (COP)",
                                    class_name="text-sm font-medium text-gray-700 mb-1",
                                ),
                                rx.el.input(
                                    name="cuantia",
                                    type="number",
                                    placeholder="250000000",
                                    required=True,
                                    class_name="w-full p-2 border rounded-md",
                                ),
                                class_name="flex-1",
                            ),
                            rx.el.div(
                                rx.el.label(
                                    "Fecha de Radicación",
                                    class_name="text-sm font-medium text-gray-700 mb-1",
                                ),
                                rx.el.input(
                                    name="fecha_radicacion",
                                    type="date",
                                    required=True,
                                    class_name="w-full p-2 border rounded-md",
                                ),
                                class_name="flex-1",
                            ),
                            class_name="flex gap-4 mb-4",
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Cancelar",
                                type="button",
                                on_click=CasosState.toggle_new_caso_modal,
                                class_name="px-4 py-2 bg-gray-200 rounded-md",
                            ),
                            rx.el.button(
                                "Radicar Caso",
                                type="submit",
                                class_name="px-4 py-2 bg-teal-600 text-white rounded-md",
                            ),
                            class_name="flex justify-end gap-4 mt-6",
                        ),
                        on_submit=CasosState.create_caso,
                    ),
                    class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white rounded-lg shadow-2xl p-8 w-full max-w-2xl z-50",
                ),
            ),
        )
    )


def actuacion_modal() -> rx.Component:
    return rx.el.div(
        rx.cond(
            CasosState.show_actuacion_modal,
            rx.el.div(
                rx.el.div(
                    class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40",
                    on_click=CasosState.toggle_actuacion_modal,
                ),
                rx.el.div(
                    rx.el.h3(
                        "Agregar Actuación",
                        class_name="text-xl font-semibold text-gray-800 mb-6",
                    ),
                    rx.el.form(
                        rx.el.div(
                            rx.el.label(
                                "Tipo de Actuación",
                                class_name="text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.select(
                                rx.el.option("Auto", value="Auto"),
                                rx.el.option("Sentencia", value="Sentencia"),
                                rx.el.option("Notificación", value="Notificación"),
                                rx.el.option("Traslado", value="Traslado"),
                                rx.el.option("Memorial", value="Memorial"),
                                rx.el.option("Otro", value="Otro"),
                                name="tipo_actuacion",
                                required=True,
                                class_name="w-full p-2 border rounded-md bg-white",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Descripción",
                                class_name="text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.textarea(
                                name="descripcion",
                                required=True,
                                class_name="w-full p-2 border rounded-md",
                                rows=4,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Cancelar",
                                type="button",
                                on_click=CasosState.toggle_actuacion_modal,
                                class_name="px-4 py-2 bg-gray-200 rounded-md",
                            ),
                            rx.el.button(
                                "Guardar Actuación",
                                type="submit",
                                class_name="px-4 py-2 bg-teal-600 text-white rounded-md",
                            ),
                            class_name="flex justify-end gap-4 mt-6",
                        ),
                        on_submit=CasosState.add_actuacion,
                    ),
                    class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white rounded-lg shadow-2xl p-8 w-full max-w-lg z-50",
                ),
            ),
        )
    )


def estado_modal() -> rx.Component:
    return rx.el.div(
        rx.cond(
            CasosState.show_estado_modal,
            rx.el.div(
                rx.el.div(
                    class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40",
                    on_click=CasosState.toggle_estado_modal,
                ),
                rx.el.div(
                    rx.el.h3(
                        "Cambiar Estado Procesal",
                        class_name="text-xl font-semibold text-gray-800 mb-6",
                    ),
                    rx.el.p(
                        "Seleccione el nuevo estado para el caso. Esta acción quedará registrada en el timeline.",
                        class_name="text-sm text-gray-600 mb-4",
                    ),
                    rx.el.select(
                        rx.foreach(
                            CasosState.estado_procesal_options,
                            lambda option: rx.el.option(option, value=option),
                        ),
                        on_change=CasosState.set_nuevo_estado_seleccionado,
                        class_name="w-full p-2 border rounded-md bg-white mb-6",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Cancelar",
                            type="button",
                            on_click=CasosState.toggle_estado_modal,
                            class_name="px-4 py-2 bg-gray-200 rounded-md",
                        ),
                        rx.el.button(
                            "Cambiar Estado",
                            on_click=CasosState.change_estado_procesal,
                            class_name="px-4 py-2 bg-teal-600 text-white rounded-md",
                        ),
                        class_name="flex justify-end gap-4 mt-6",
                    ),
                    class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white rounded-lg shadow-2xl p-8 w-full max-w-md z-50",
                ),
            ),
        )
    )