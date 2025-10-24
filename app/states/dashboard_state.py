import reflex as rx
from typing import TypedDict


class KPI(TypedDict):
    title: str
    value: str
    color: str
    icon: str


class FinancialSummary(TypedDict):
    ingresos: float
    gastos: float
    utilidad: float


class Alert(TypedDict):
    case: str
    time: str


class Task(TypedDict):
    id: int
    description: str
    completed: bool


class AbogadoPerformance(TypedDict):
    name: str
    active_cases: int
    success_rate: str


class DashboardState(rx.State):
    kpis: list[KPI] = [
        {
            "title": "Casos Activos",
            "value": "74",
            "color": "text-teal-500",
            "icon": "folder-kanban",
        },
        {
            "title": "Casos Ganados",
            "value": "12",
            "color": "text-green-500",
            "icon": "check-circle-2",
        },
        {
            "title": "Casos Perdidos",
            "value": "3",
            "color": "text-red-500",
            "icon": "x-circle",
        },
        {
            "title": "Cartera por Cobrar",
            "value": "$125.4M",
            "color": "text-blue-500",
            "icon": "landmark",
        },
    ]
    proximos_vencimientos: list[str] = [
        "Contestación Demanda - 2023-00123 (3 días)",
        "Recurso Apelación - 2022-00789 (5 días)",
        "Presentar Pruebas - 2023-00456 (7 días)",
    ]
    financial_summary: FinancialSummary = {
        "ingresos": 85000000.0,
        "gastos": 22000000.0,
        "utilidad": 63000000.0,
    }
    critical_alerts: list[Alert] = [
        {"case": "Caso 2023-00123", "time": "Mañana 10:00 AM"},
        {"case": "Caso 2023-00456", "time": "En 48 horas"},
    ]
    daily_tasks: list[Task] = [
        {
            "id": 1,
            "description": "Elaborar memorial para caso 2022-00789",
            "completed": False,
        },
        {"id": 2, "description": "Llamar a cliente Sr. Perez", "completed": True},
        {
            "id": 3,
            "description": "Revisar estado de cuenta Tyba 2023-00123",
            "completed": False,
        },
    ]
    abogado_performance: list[AbogadoPerformance] = [
        {"name": "Dr. Ramirez", "active_cases": 25, "success_rate": "85%"},
        {"name": "Dra. Gomez", "active_cases": 20, "success_rate": "92%"},
        {"name": "Dr. Soto", "active_cases": 29, "success_rate": "78%"},
    ]
    casos_por_estado_data: list[dict] = [
        {"name": "Radicado", "value": 15, "fill": "#14B8A6"},
        {"name": "Admitido", "value": 25, "fill": "#06B6D4"},
        {"name": "Pruebas", "value": 20, "fill": "#3B82F6"},
        {"name": "Sentencia", "value": 8, "fill": "#8B5CF6"},
        {"name": "Apelación", "value": 4, "fill": "#D946EF"},
        {"name": "Archivo", "value": 2, "fill": "#6B7280"},
    ]
    ingresos_mensuales_data: list[dict] = [
        {"month": "Ene", "ingresos": 65},
        {"month": "Feb", "ingresos": 59},
        {"month": "Mar", "ingresos": 80},
        {"month": "Abr", "ingresos": 81},
        {"month": "May", "ingresos": 56},
        {"month": "Jun", "ingresos": 85},
    ]
    tasa_exito_data: list[dict] = [
        {"year": "2020", "tasa": 75},
        {"year": "2021", "tasa": 78},
        {"year": "2022", "tasa": 82},
        {"year": "2023", "tasa": 88},
    ]

    @rx.event
    def toggle_task(self, task_id: int):
        for i, task in enumerate(self.daily_tasks):
            if task["id"] == task_id:
                self.daily_tasks[i]["completed"] = not self.daily_tasks[i]["completed"]
                break