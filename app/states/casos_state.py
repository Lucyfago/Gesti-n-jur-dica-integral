import reflex as rx
from typing import TypedDict, Optional
from enum import Enum
import datetime
import logging
from app.utils.terminos import calcular_fecha_vencimiento, dias_restantes


class TipoProceso(Enum):
    CIVIL = "Civil"
    LABORAL = "Laboral"
    PENAL = "Penal"
    ADMINISTRATIVO = "Administrativo"
    FAMILIA = "Familia"


class EstadoProcesal(Enum):
    RADICADO = "Radicado"
    EN_REPARTO = "En Reparto"
    ADMITIDO = "Admitido"
    CONTESTACION = "Contestación"
    PRUEBAS = "Pruebas"
    ALEGATOS = "Alegatos"
    SENTENCIA_1 = "Sentencia 1ª Instancia"
    APELACION = "Apelación"
    SENTENCIA_2 = "Sentencia 2ª Instancia"
    EJECUTORIADO = "Ejecutoriado"
    ARCHIVO = "Archivo"


class Actuacion(TypedDict):
    fecha: str
    tipo: str
    descripcion: str


class Termino(TypedDict):
    id: int
    descripcion: str
    fecha_vencimiento: str
    dias_restantes: int


class Caso(TypedDict):
    id: int
    radicado: str
    tipo_proceso: str
    juzgado: str
    demandante: str
    demandado: str
    cuantia: float
    fecha_radicacion: str
    estado_actual: str
    abogado_responsable: str
    actuaciones: list[Actuacion]
    terminos: list[Termino]


class CasosState(rx.State):
    casos: list[Caso] = [
        {
            "id": 1,
            "radicado": "11001-31-03-001-2024-00123-00",
            "tipo_proceso": TipoProceso.CIVIL.value,
            "juzgado": "Juzgado 1° Civil del Circuito de Bogotá",
            "demandante": "Constructora XYZ S.A.S",
            "demandado": "Inversiones ABC Ltda.",
            "cuantia": 250000000.0,
            "fecha_radicacion": "2024-03-15",
            "estado_actual": EstadoProcesal.ADMITIDO.value,
            "abogado_responsable": "Dr. Ramirez",
            "actuaciones": [
                {
                    "fecha": "2024-03-20",
                    "tipo": "Auto",
                    "descripcion": "Se admite la demanda.",
                },
                {
                    "fecha": "2024-03-15",
                    "tipo": "Radicación",
                    "descripcion": "Se radica demanda ejecutiva.",
                },
            ],
            "terminos": [
                {
                    "id": 1,
                    "descripcion": "Contestación de la demanda",
                    "fecha_vencimiento": (
                        datetime.date.today() + datetime.timedelta(days=5)
                    ).isoformat(),
                }
            ],
        },
        {
            "id": 2,
            "radicado": "11001-41-00-002-2023-00456-00",
            "tipo_proceso": TipoProceso.LABORAL.value,
            "juzgado": "Juzgado 2° Laboral del Circuito de Bogotá",
            "demandante": "Ana María Rodríguez",
            "demandado": "Servicios Generales S.A.",
            "cuantia": 45000000.0,
            "fecha_radicacion": "2023-11-10",
            "estado_actual": EstadoProcesal.PRUEBAS.value,
            "abogado_responsable": "Dra. Gomez",
            "actuaciones": [
                {
                    "fecha": "2024-02-05",
                    "tipo": "Audiencia",
                    "descripcion": "Audiencia de trámite y juzgamiento.",
                },
                {
                    "fecha": "2023-12-01",
                    "tipo": "Contestación",
                    "descripcion": "La parte demandada contesta la demanda.",
                },
            ],
            "terminos": [],
        },
        {
            "id": 3,
            "radicado": "11001-60-00-003-2022-00789-00",
            "tipo_proceso": TipoProceso.PENAL.value,
            "juzgado": "Juzgado 3° Penal del Circuito con Función de Conocimiento",
            "demandante": "Fiscalía General de la Nación",
            "demandado": "Carlos Pérez",
            "cuantia": 0.0,
            "fecha_radicacion": "2022-09-01",
            "estado_actual": EstadoProcesal.SENTENCIA_1.value,
            "abogado_responsable": "Dr. Soto",
            "actuaciones": [
                {
                    "fecha": "2024-01-30",
                    "tipo": "Sentencia",
                    "descripcion": "Se emite sentido del fallo condenatorio.",
                }
            ],
            "terminos": [],
        },
        {
            "id": 4,
            "radicado": "11001-03-24-000-2024-00011-00",
            "tipo_proceso": TipoProceso.ADMINISTRATIVO.value,
            "juzgado": "Tribunal Administrativo de Cundinamarca",
            "demandante": "Unión Temporal Vías Futuras",
            "demandado": "Nación - INVIAS",
            "cuantia": 1200000000.0,
            "fecha_radicacion": "2024-02-28",
            "estado_actual": EstadoProcesal.RADICADO.value,
            "abogado_responsable": "Dr. Ramirez",
            "actuaciones": [
                {
                    "fecha": "2024-02-28",
                    "tipo": "Radicación",
                    "descripcion": "Se presenta medio de control de controversias contractuales.",
                }
            ],
            "terminos": [
                {
                    "id": 2,
                    "descripcion": "Auto admisorio",
                    "fecha_vencimiento": (
                        datetime.date.today() + datetime.timedelta(days=2)
                    ).isoformat(),
                }
            ],
        },
        {
            "id": 5,
            "radicado": "11001-31-10-005-2023-00999-00",
            "tipo_proceso": TipoProceso.FAMILIA.value,
            "juzgado": "Juzgado 5° de Familia de Bogotá",
            "demandante": "Luisa Fernanda Herrera",
            "demandado": "Pedro Pablo Martinez",
            "cuantia": 0.0,
            "fecha_radicacion": "2023-10-20",
            "estado_actual": EstadoProcesal.CONTESTACION.value,
            "abogado_responsable": "Dra. Gomez",
            "actuaciones": [],
            "terminos": [],
        },
        {
            "id": 6,
            "radicado": "11001-31-03-001-2021-00555-01",
            "tipo_proceso": TipoProceso.CIVIL.value,
            "juzgado": "Tribunal Superior de Bogotá - Sala Civil",
            "demandante": "Inmobiliaria Segura S.A.",
            "demandado": "Arrendamientos Express SAS",
            "cuantia": 80000000.0,
            "fecha_radicacion": "2021-08-12",
            "estado_actual": EstadoProcesal.APELACION.value,
            "abogado_responsable": "Dr. Soto",
            "actuaciones": [],
            "terminos": [],
        },
        {
            "id": 7,
            "radicado": "11001-41-00-010-2020-00333-00",
            "tipo_proceso": TipoProceso.LABORAL.value,
            "juzgado": "Juzgado 10° Laboral del Circuito de Bogotá",
            "demandante": "Sindicato de Trabajadores Unidos",
            "demandado": "Manufacturas Colombianas S.A.",
            "cuantia": 0.0,
            "fecha_radicacion": "2020-05-01",
            "estado_actual": EstadoProcesal.EJECUTORIADO.value,
            "abogado_responsable": "Dr. Ramirez",
            "actuaciones": [],
            "terminos": [],
        },
    ]
    current_caso_id: Optional[int] = None
    filter_tipo_proceso: str = ""
    filter_estado: str = ""
    filter_abogado: str = ""
    search_query: str = ""
    show_new_caso_modal: bool = False
    show_actuacion_modal: bool = False
    show_estado_modal: bool = False
    nuevo_estado_seleccionado: str = ""

    @rx.var
    def tipo_proceso_options(self) -> list[str]:
        return [member.value for member in TipoProceso]

    @rx.var
    def estado_procesal_options(self) -> list[str]:
        return [member.value for member in EstadoProcesal]

    @rx.var
    def current_caso(self) -> Optional[Caso]:
        if self.current_caso_id is None:
            return None
        for caso in self.casos:
            if caso["id"] == self.current_caso_id:
                terminos_calculados = []
                for t in caso.get("terminos", []):
                    try:
                        fecha_venc = datetime.date.fromisoformat(t["fecha_vencimiento"])
                        t["dias_restantes"] = dias_restantes(fecha_venc)
                        terminos_calculados.append(t)
                    except (ValueError, TypeError) as e:
                        logging.exception(
                            f"Error parsing date for termino {t.get('id')}: {e}"
                        )
                caso["terminos"] = terminos_calculados
                return caso
        return None

    @rx.var
    def filtered_casos(self) -> list[Caso]:
        query = self.search_query.lower()
        return [
            caso
            for caso in self.casos
            if (
                self.filter_tipo_proceso == ""
                or caso["tipo_proceso"] == self.filter_tipo_proceso
            )
            and (
                self.filter_estado == "" or caso["estado_actual"] == self.filter_estado
            )
            and (
                self.filter_abogado == ""
                or caso["abogado_responsable"] == self.filter_abogado
            )
            and (
                query == ""
                or query in caso["radicado"].lower()
                or query in caso["demandante"].lower()
                or (query in caso["demandado"].lower())
            )
        ]

    @rx.event
    def set_current_caso_from_param(self):
        """Establece el caso actual desde el parámetro de la URL."""
        try:
            self.current_caso_id = int(self.router.page.params.get("caso_id", ""))
        except (ValueError, TypeError) as e:
            logging.exception(f"Error: {e}")
            self.current_caso_id = None

    @rx.event
    def create_caso(self, form_data: dict):
        try:
            new_id = max([c["id"] for c in self.casos]) + 1 if self.casos else 1
            nuevo_caso: Caso = {
                "id": new_id,
                "radicado": form_data["radicado"],
                "tipo_proceso": form_data["tipo_proceso"],
                "juzgado": form_data["juzgado"],
                "demandante": form_data["demandante"],
                "demandado": form_data["demandado"],
                "cuantia": float(form_data["cuantia"]),
                "fecha_radicacion": form_data["fecha_radicacion"],
                "estado_actual": EstadoProcesal.RADICADO.value,
                "abogado_responsable": form_data["abogado_responsable"],
                "actuaciones": [
                    {
                        "fecha": datetime.date.today().isoformat(),
                        "tipo": "Radicación",
                        "descripcion": "Se radica el proceso en la plataforma.",
                    }
                ],
                "terminos": [],
            }
            self.casos.insert(0, nuevo_caso)
            self.show_new_caso_modal = False
        except Exception as e:
            logging.exception(f"Error creando caso: {e}")

    @rx.event
    def add_actuacion(self, form_data: dict):
        if self.current_caso_id is None:
            return
        for i, caso in enumerate(self.casos):
            if caso["id"] == self.current_caso_id:
                nueva_actuacion = {
                    "fecha": datetime.date.today().isoformat(),
                    "tipo": form_data["tipo_actuacion"],
                    "descripcion": form_data["descripcion"],
                }
                self.casos[i]["actuaciones"].insert(0, nueva_actuacion)
                self.show_actuacion_modal = False
                break

    @rx.event
    def change_estado_procesal(self):
        if self.current_caso_id is None or not self.nuevo_estado_seleccionado:
            return
        for i, caso in enumerate(self.casos):
            if caso["id"] == self.current_caso_id:
                estado_anterior = self.casos[i]["estado_actual"]
                self.casos[i]["estado_actual"] = self.nuevo_estado_seleccionado
                actuacion_cambio = {
                    "fecha": datetime.date.today().isoformat(),
                    "tipo": "Cambio de Estado",
                    "descripcion": f"El estado del proceso cambió de '{estado_anterior}' a '{self.nuevo_estado_seleccionado}'.",
                }
                self.casos[i]["actuaciones"].insert(0, actuacion_cambio)
                self.show_estado_modal = False
                self.nuevo_estado_seleccionado = ""
                break

    @rx.event
    def toggle_new_caso_modal(self):
        self.show_new_caso_modal = not self.show_new_caso_modal

    @rx.event
    def toggle_actuacion_modal(self):
        self.show_actuacion_modal = not self.show_actuacion_modal

    @rx.event
    def toggle_estado_modal(self):
        self.show_estado_modal = not self.show_estado_modal

    @rx.event
    def set_nuevo_estado_seleccionado(self, estado: str):
        self.nuevo_estado_seleccionado = estado

    @rx.event
    def set_search_query(self, query: str):
        self.search_query = query

    @rx.event
    def set_filter_tipo_proceso(self, tipo: str):
        self.filter_tipo_proceso = tipo

    @rx.event
    def set_filter_estado(self, estado: str):
        self.filter_estado = estado

    @rx.event
    def set_filter_abogado(self, abogado: str):
        self.filter_abogado = abogado

    @rx.event
    def apply_filters(self):
        pass