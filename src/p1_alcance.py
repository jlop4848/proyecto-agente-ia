# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Proyecto adaptado del caso de cotizaciones de Tecnocómputo (datos 100 % sintéticos).

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "Asistente de Cotizaciones y Soporte Técnico de Tecnocómputo",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "En el área de mostrador y atención digital de Tecnocómputo llegan solicitudes de cotización en lenguaje natural (sublimación, papelería, impresión 3D y asesoría técnica) con pedidos en pesos o dólares.",
    "brecha":    "Actualmente las cotizaciones se calculan a mano buscando precios en catálogo, revisando el tipo de cambio y redactando el correo uno por uno, lo que toma alrededor de 12 minutos por cliente y expone a errores de cálculo.",
    "impacto":   "Los clientes esperan demasiado por una respuesta, el personal descuida la atención en mostrador y un precio mal calculado puede generar pérdidas económicas o desconfianza.",
    "necesidad": "Un agente en código que consulte el catálogo, calcule totales exactos en MXN y USD, resuelva dudas técnicas con documentación verificable y pida aprobación humana antes de enviar cualquier correo al cliente.",

    # ── 3 tareas verificables: (tarea, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Consulta el catálogo sintético de productos y calcula la cotización exacta en MXN y su equivalente en USD usando el tipo de cambio vigente (API REST)", False, ""),
        ("Responde consultas del área de asesoría técnica buscando en la documentación oficial mediante un servidor MCP en línea", False, ""),
        ("Envía la cotización formal por correo electrónico al cliente registrado que la solicitó", True,
         "Enviar un correo es una acción externa e irreversible: un error en el precio o en el destinatario compromete la operación del negocio y puede filtrar datos."),
    ],

    # ── Lo que el agente NO hace (límites claros de alcance)
    "no_hace": [
        "No procesa pagos, cobros ni reembolsos.",
        "No cotiza productos ni servicios que no estén registrados en el catálogo.",
        "No envía correos a direcciones que no pertenezcan a clientes registrados ni sin aprobación humana.",
        "No inventa precios, tipos de cambio ni enlaces técnicos cuando un servicio externo falla.",
    ],

    # ── Requisitos funcionales y no funcionales
    "requisitos_funcionales": [
        "Listar el catálogo, leer solicitudes de cotización y consultar datos de clientes registrados.",
        "Calcular cotizaciones exactas validando producto y cantidad mediante una herramienta propia.",
        "Consultar el tipo de cambio USD/MXN en una API REST pública y buscar documentación técnica vía MCP en línea.",
        "Registrar la cotización y pausar para aprobación humana antes de ejecutar el envío de correo.",
    ],
    "requisitos_no_funcionales": [
        "Responder cada solicitud en menos de 30 segundos usando el modelo gratuito gemini-3.1-flash-lite.",
        "Pausar y reanudar ejecuciones mediante aprobación humana y conservar memoria persistente tras reinicios (SQLite).",
        "Seguridad: ninguna llave de API en el código ni en capturas, datos 100 % sintéticos y enmascarado de tarjetas y teléfonos antes de llegar al modelo.",
    ],
}

# ── Reemplaza esta URL en la Etapa 7 cuando crees tu repositorio público en GitHub
ENLACE_REPO = "https://github.com/TU-USUARIO/TU-REPOSITORIO"
