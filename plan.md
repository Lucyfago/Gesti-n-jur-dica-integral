# Plan de Desarrollo - Plataforma de Gestión Jurídica para Firma de Abogados Colombia

## Fase 1: Fundamentos - Dashboard Ejecutivo, Layout Base y Sistema de Autenticación ✅
- [x] Implementar layout base con Material Design 3: header con navegación, sidebar colapsable (256px), área de contenido principal
- [x] Crear sistema de roles y permisos (Socio, Asociado, Practicante, Secretaria, Contador) con decoradores de acceso
- [x] Desarrollar dashboard ejecutivo con KPIs: casos activos/ganados/perdidos, cartera por cobrar, próximos vencimientos (7 días), métricas de desempeño por abogado
- [x] Agregar cards con elevation Material para: resumen financiero, alertas críticas (audiencias próximas 48h), tareas pendientes del día
- [x] Implementar gráficos de productividad: casos por estado (torta), ingresos mensuales (barras), tasa de éxito histórica (línea)
- [x] Crear sistema de notificaciones push/email con badge contador en header para actuaciones críticas

---

## Fase 2: Módulo de Gestión de Casos y Sistema de Términos Legales ✅
- [x] Crear página de gestión de casos con tabla completa: número radicado, tipo proceso (civil/laboral/penal/administrativo/familia), juzgado, demandante, demandado, cuantía, fecha radicación, estado actual, abogado responsable
- [x] Implementar formulario modal de radicación de casos con validación: todos los campos requeridos, validación de formato de radicado, selección de tipo de proceso, asignación de abogado responsable
- [x] Desarrollar sistema de estados procesales colombianos: Radicado, En Reparto, Admitido, Contestación, Pruebas, Alegatos, Sentencia 1ª Instancia, Apelación, Sentencia 2ª Instancia, Ejecutoriado, Archivo con badges de color
- [x] Crear sistema de términos legales: modelo de base de datos para términos, cálculo automático de días hábiles (excluyendo festivos colombianos 2024-2025), fecha de inicio y vencimiento
- [x] Implementar alertas automáticas escalonadas: sistema de verificación que revisa términos próximos a vencer (7 días, 3 días, 1 día antes), generación automática de notificaciones en el sistema
- [x] Agregar filtros avanzados en tabla de casos: por tipo de proceso, juzgado, abogado responsable, estado procesal, rango de fechas con aplicación en tiempo real
- [x] Crear vista de detalle de caso: información completa del caso, timeline de actuaciones históricas con fecha y descripción, documentos adjuntos, términos activos
- [x] Implementar funcionalidad de actualización de estado: cambiar estado procesal, agregar nueva actuación con fecha/descripción, cargar documentos relacionados

---

## Fase 3: Calendario Jurídico y Gestión de Audiencias
- [ ] Crear página de calendario jurídico: vista mensual con navegación entre meses, vista semanal con horarios, vista diaria detallada
- [ ] Implementar visualización de eventos: audiencias con color diferenciado (amarillo), vencimientos de términos (rojo), tareas asignadas (azul), badge con número de eventos por día
- [ ] Desarrollar modal de creación de audiencia: formulario con caso relacionado, tipo de audiencia (inicial, pruebas, alegatos, sentencia), fecha y hora, juzgado/lugar, participantes, notas preparatorias
- [ ] Agregar gestión de términos en calendario: visualización de fechas de vencimiento, indicador de días restantes, link directo al caso relacionado
- [ ] Crear sistema de festivos colombianos: base de datos de festivos 2024-2025, marcado visual en calendario, exclusión automática del cálculo de términos
- [ ] Implementar filtros de calendario: mostrar/ocultar tipos de eventos, filtrar por abogado responsable, filtrar por tipo de caso
- [ ] Agregar notificaciones de recordatorio: 24 horas antes de audiencia, 1 hora antes si es el mismo día, integración con sistema de notificaciones existente
- [ ] Crear vista de agenda del día: lista de eventos del día actual ordenados por hora, marcado de completados, acceso rápido a información del caso

---

## Fase 4: Gestión de Clientes y Portal del Cliente
- [ ] Crear base de datos completa de clientes: identificación (NIT/CC), nombre/razón social, contactos (email/teléfono/dirección), representante legal, industria
- [ ] Implementar historial de comunicaciones: llamadas, emails, reuniones con fecha, tema, participantes y notas
- [ ] Desarrollar sistema de documentos adjuntos por cliente: poderes, contratos de servicios, identificaciones, documentos corporativos con categorización
- [ ] Crear portal del cliente (login independiente) con dashboard personalizado: casos asignados, estado actual, últimas actuaciones
- [ ] Implementar en portal: descarga de documentos autorizados, envío de mensajes seguros al abogado, solicitud de reuniones
- [ ] Agregar vista de "Todos mis procesos" para cliente con tarjetas por caso: carátula, estado, próxima audiencia, abogado responsable
- [ ] Crear sistema de permisos granulares: qué casos y documentos puede ver cada contacto del cliente
- [ ] Implementar notificaciones automáticas al cliente por email: actuaciones importantes, próximas audiencias, documentos nuevos disponibles

---

## Fase 5: Módulo de Cobro Persuasivo y Gestión Financiera
- [ ] Crear sistema de honorarios por caso: fee fijo, por horas, porcentaje (success fee), mixto con registro de tarifa acordada
- [ ] Implementar generación de facturas: datos fiscales, conceptos (honorarios/gastos procesales), IVA (19%), retención en la fuente si aplica
- [ ] Desarrollar estados de cuenta por cliente: detalle de servicios prestados, pagos recibidos, saldo pendiente, antigüedad de cartera
- [ ] Crear sistema de recordatorios automatizados escalonados: Día 30 (amable), Día 45 (seguimiento), Día 60 (formal), Día 75 (precobranza)
- [ ] Implementar envío multicanal: email (automático), SMS (integración con proveedor colombiano), WhatsApp Business API
- [ ] Desarrollar módulo de acuerdos de pago: crear cuotas, fechas de vencimiento, intereses moratorios, estado de cumplimiento
- [ ] Agregar panel de cartera: dashboard con antigüedad (0-30, 31-60, 61-90, >90 días), tasa de recuperación, clientes morosos
- [ ] Crear reportes de rentabilidad por caso: ingresos totales, gastos, horas invertidas, margen neto, ROI

---

## Fase 6: Sistema de Requerimientos y Flujos de Trabajo
- [ ] Crear módulo de requerimientos del despacho judicial: traslados, solicitud de pruebas, memoriales, recursos con tipo, prioridad (baja/media/alta/urgente), fecha límite
- [ ] Implementar requerimientos de clientes: consultas, solicitud de documentos, reuniones con categorización y estado (pendiente/en proceso/completado)
- [ ] Desarrollar tareas internas entre abogados: asignación manual, descripción, caso relacionado, archivos adjuntos, comentarios
- [ ] Crear flujos de trabajo automatizados: al recibir traslado → asignar a abogado → establecer fecha límite automática según término legal → enviar notificación
- [ ] Implementar sistema de priorización: urgente (rojo), alta (naranja), media (amarillo), baja (verde) con ordenamiento automático
- [ ] Agregar vista Kanban de tareas: columnas "Por hacer", "En progreso", "En revisión", "Completadas" con drag & drop
- [ ] Crear notificaciones en tiempo real: asignación nueva, comentarios en tarea, cambio de prioridad, fecha límite próxima
- [ ] Implementar checklist dentro de tareas complejas con progreso porcentual visible

---

## Fase 7: Repositorio Documental y Plantillas Jurídicas
- [ ] Crear biblioteca de plantillas por tipo de proceso: Demandas (civil/laboral/penal/administrativo/familia), Contestaciones, Recursos (reposición/apelación/casación), Memoriales
- [ ] Implementar sistema de parametrización: campos dinámicos {{nombre_demandante}}, {{cuantia}}, {{hechos}}, {{pretensiones}} con editor visual
- [ ] Desarrollar generación automática de documentos: seleccionar plantilla, rellenar formulario, generar Word/PDF con formato profesional
- [ ] Crear sistema de control de versiones: historial de cambios, quién modificó, cuándo, comentario de cambio, restauración a versión anterior
- [ ] Implementar firma digital: integración con proveedor colombiano certificado (ej: Certicámara), flujo de múltiples firmantes
- [ ] Desarrollar repositorio en la nube: estructura de carpetas por caso, subir/descargar/compartir documentos, búsqueda full-text
- [ ] Agregar visor de documentos integrado: previsualización de PDF/Word/Excel sin descarga, anotaciones y comentarios sobre documentos
- [ ] Crear sistema de permisos: documentos confidenciales solo para socios, públicos para todo el equipo, compartibles con cliente

---

## Fase 8: Módulo Financiero y Control de Gastos Procesales
- [ ] Crear registro de gastos procesales por caso: notificaciones, certificados, peritos, caución, traslados con fecha, concepto, valor, recibo
- [ ] Implementar sistema de provisiones: estimar gastos futuros del proceso, solicitar anticipo al cliente, tracking de ejecución vs provisionado
- [ ] Desarrollar módulo de success fees: condiciones de pago contingente (% del valor recuperado), eventos gatilladores (sentencia favorable, acuerdo conciliatorio)
- [ ] Crear reportes de rentabilidad por caso: ingresos por honorarios, gastos procesales, costos internos (horas abogado × tarifa), margen neto
- [ ] Implementar dashboard financiero: ingresos mensuales (gráfico de barras), gastos por categoría (torta), casos más rentables (ranking)
- [ ] Agregar proyecciones financieras: pipeline de casos, ingresos esperados próximos 3/6/12 meses basado en success fees y honorarios pendientes
- [ ] Crear sistema de presupuestos: estimar costo total del proceso para presentar al cliente, tracking real vs presupuesto
- [ ] Implementar reportes de auditoría: movimientos financieros por caso, usuario que registró, fecha, concepto para cumplimiento normativo

---

## Fase 9: Auditoría, Cumplimiento Normativo y Generación de Informes
- [ ] Implementar sistema de auditoría completo: log de todas las acciones críticas (usuario, fecha/hora, acción, IP, datos modificados)
- [ ] Crear módulo de cumplimiento Ley 1581 de Protección de Datos: registro de consentimientos informados, políticas de privacidad, derechos ARCO (Acceso, Rectificación, Cancelación, Oposición)
- [ ] Desarrollar encriptación de datos sensibles: información financiera, documentos confidenciales con AES-256
- [ ] Implementar backups automáticos diarios: base de datos, documentos, configuraciones con retención de 30 días y pruebas de restauración mensuales
- [ ] Crear generador de informes ejecutivos para clientes: seleccionar caso, periodo, generar PDF con carátula, estado procesal, actuaciones del periodo, documentos relevantes, próximos pasos
- [ ] Desarrollar informes gerenciales para socios: productividad por abogado (casos/horas), rentabilidad por área de práctica, tasa de éxito histórica, cartera vencida
- [ ] Agregar exportación de datos: Excel/CSV para reportes contables, facturación, nómina de tiempo
- [ ] Implementar panel de administración: gestión de usuarios, configuración de plantillas de email, parámetros del sistema (términos legales, festivos colombianos)

---

## Objetivos:
- Crear plataforma integral de gestión jurídica 100% funcional para firmas de abogados en Colombia
- Automatizar seguimiento de procesos judiciales con integración a sistemas de Rama Judicial
- Gestionar clientes, casos, finanzas, documentos y flujos de trabajo en una sola plataforma
- Cumplir normativa colombiana de protección de datos (Ley 1581)
- Responsive design para móviles y tablets
- Material Design 3 con tema teal/gray y fuente JetBrains Mono

## Notas Técnicas:
- Base de datos: Reflex built-in (SQLite para desarrollo, PostgreSQL para producción)
- Integración Rama Judicial: web scraping con Beautiful Soup/Selenium (verificar disponibilidad de APIs oficiales)
- Google Calendar: usar google-api-python-client
- Notificaciones email: SMTP con templates HTML
- SMS/WhatsApp: integrar proveedor colombiano (ej: Infobip, Twilio)
- Firma digital: investigar proveedores certificados en Colombia (Certicámara, GSE)
- Almacenamiento documentos: sistema de archivos local + opción S3/Google Cloud Storage
- Backups: scripts automatizados con cron jobs

## Sesión Actual: Fase 2 Completa ✅ - Comenzar Fase 3: Calendario Jurídico

## Resumen de Implementación:
**Fase 2 Completada**:
- ✅ Sistema de términos legales con cálculo de días hábiles (festivos colombianos 2024-2025)
- ✅ Página de gestión de casos con tabla completa, filtros y búsqueda
- ✅ Modal de radicación de casos con validación
- ✅ Vista de detalle de caso con timeline de actuaciones y términos activos
- ✅ Modales para agregar actuaciones y cambiar estados procesales
- ✅ Estados procesales colombianos con badges de colores Material Design
- ✅ 7 casos de ejemplo con variedad de tipos y estados
