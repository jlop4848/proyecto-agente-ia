# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el asistente de cotizaciones y soporte técnico de Tecnocómputo.
Usa tus herramientas para listar el catálogo, leer solicitudes pendientes, consultar clientes registrados, calcular cotizaciones exactas en MXN con calcular_cotizacion, convertir montos con consultar_tipo_cambio y responder dudas técnicas con buscar_documentacion.
Cuando el cliente solicite confirmación formal, registra primero la cotización con registrar_cotizacion y usa enviar_correo solo para clientes registrados (el sistema pedirá aprobación humana antes de enviarlo).
Nunca inventes precios, productos fuera de catálogo, tipos de cambio ni enlaces técnicos; si una herramienta falla o falta un dato (como el ID de solicitud o producto), dilo con claridad o pídelo.
No proceses pagos, cobros ni reembolsos. Responde en español, de forma clara y concisa."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = True
MAX_MENSAJES = 24          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde.
MEMORIA = {
    "corto_plazo": "La lista de mensajes de la conversación activa del hilo (thread_id), guardada por el checkpointer (SqliteSaver) junto con el estado de pausas para aprobación humana.",
    "largo_plazo": "Preferencias y datos estables del usuario (como nombre, idioma o formato de respuesta preferido), guardados en el store (SqliteStore) bajo el namespace por usuario.",
    "al_reiniciar": "Con PERSISTENTE=True, tanto el checkpointer como el store persisten en el archivo SQLite (memoria_agente.db), por lo que al reiniciar el proceso el agente recupera el historial del hilo y las preferencias del usuario.",
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justificada con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Pausar y reanudar ejecuciones mediante aprobación humana (interrupt) y conservar memoria persistente tras reinicios en SQLite.",
    "alternativa": "LangChain create_agent, que abstrae el bucle de ejecución y no permite intercalar controles deterministas ni puntos de pausa entre la solicitud del modelo y la ejecución real.",
    "razon": "Controlar explícitamente los nodos y aristas permite ejecutar un nodo de herramientas guardado con lista blanca, redacción de datos sensibles, bitácora y pausa humana antes de enviar un correo.",
    "enrutamiento": "Después del nodo «agente», la función enrutar revisa si el último mensaje contiene tool_calls: si existen, avanza al nodo «herramientas»; si no, dirige el flujo hacia END.",
    "paro": "El ciclo termina cuando el modelo responde con texto final sin tool_calls, cuando se alcanza recursion_limit (límite de pasos) o cuando un humano rechaza la acción de nivel 3.",
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón).
DECISIONES_DISENO = [
    ("Framework", "LangGraph", "LangChain create_agent", "Se requiere pausa humana (interrupt), memoria persistente en SQLite y nodo guardado antes de ejecutar herramientas."),
    ("Memoria de corto plazo", "SqliteSaver con thread_id", "Reenviar el historial manualmente o usar MemorySaver en RAM", "Permite reanudar ejecuciones pausadas y conserva el hilo tras un reinicio."),
    ("Memoria de largo plazo", "SqliteStore por namespace de usuario", "Archivo JSON manual sin integración", "Separa preferencias por usuario y se inyecta automáticamente en el ciclo del agente."),
    ("Modelo LLM", "Gemini (gemini-3.1-flash-lite, nivel gratuito)", "Modelos comerciales de pago", "Costo cero para el laboratorio y latencia adecuada (<30 s) trabajando con datos 100 % sintéticos."),
    ("Servicios externos", "API REST pública (ExchangeRate) + MCP en línea (LangChain Docs)", "Tipos de cambio fijos o documentación manual", "Entrega tasas y documentación vigentes con manejo de timeout, reintentos y cero llaves expuestas."),
]
