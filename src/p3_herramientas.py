# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
# Conecta el catálogo y solicitudes de mesa.py con:
#   A) Herramienta propia: calcular_cotizacion (valida producto en catálogo, cantidad y descuento; calcula IVA 16%)
#   B) Servicio externo 1 (API REST): consultar_tipo_cambio (open.er-api.com, sin llave, con timeout y reintentos)
#   C) Servicio externo 2 (MCP en línea): buscar_documentacion (docs.langchain.com/mcp)
import re

from langchain_core.tools import tool

import mesa
from motor import buscar_en_mcp, llamar_api

_MONEDA_RE = re.compile(r"^[A-Za-z]{3}$")


# ══ A) TU HERRAMIENTA PROPIA ═══════════════════════════════════════════════════════════════════════
@tool
def calcular_cotizacion(producto_id: str, cantidad: int, descuento_porcentaje: float = 0.0) -> dict:
    """Calcula la cotización exacta en MXN (subtotal, descuento, IVA 16% y total) para un producto registrado en el catálogo de Tecnocómputo.
    Úsala siempre que el cliente pida cotizar un producto por su producto_id (por ejemplo P-01, P-02, P-03) y cantidad.
    No cotiza productos fuera del catálogo; si no conoces el producto_id, consulta primero listar_catalogo."""
    # 1) Validación robusta contra entradas malformadas
    if not mesa._producto_valido(producto_id):
        return {"error": "producto_id inválido: debe tener el formato P-01"}
    pid = producto_id.strip().upper()
    prod = mesa._producto(pid)
    if not prod:
        return {"error": f"No existe el producto {pid} en el catálogo. No se cotizan productos no registrados."}
    if not isinstance(cantidad, int) or isinstance(cantidad, bool) or not (1 <= cantidad <= 1000):
        return {"error": "cantidad inválida: debe ser un número entero entre 1 y 1000"}
    if not isinstance(descuento_porcentaje, (int, float)) or isinstance(descuento_porcentaje, bool):
        return {"error": "descuento_porcentaje inválido: debe ser numérico"}
    descuento = float(descuento_porcentaje)
    if not (0.0 <= descuento <= 30.0):
        return {"error": "descuento_porcentaje inválido: el rango permitido es de 0 a 30%"}

    # 2) Cálculo exacto en pesos mexicanos
    precio_unit = float(prod["precio_mxn"])
    subtotal = round(precio_unit * cantidad, 2)
    monto_desc = round(subtotal * (descuento / 100.0), 2)
    base_iva = round(subtotal - monto_desc, 2)
    iva = round(base_iva * 0.16, 2)
    total_mxn = round(base_iva + iva, 2)

    return {
        "producto_id": pid,
        "nombre": prod["nombre"],
        "categoria": prod["categoria"],
        "cantidad": cantidad,
        "precio_unitario_mxn": precio_unit,
        "subtotal_mxn": subtotal,
        "descuento_porcentaje": descuento,
        "descuento_mxn": monto_desc,
        "iva_16_mxn": iva,
        "total_mxn": total_mxn,
    }


# ══ B) SERVICIO EXTERNO 1 · API REST de tipo de cambio (pública, sin llave) ════════════════════════
@tool
def consultar_tipo_cambio(moneda_origen: str = "MXN", moneda_destino: str = "USD", monto: float = 1.0) -> dict:
    """Consulta el tipo de cambio vigente en una API REST pública y convierte un monto entre divisas (por ejemplo MXN a USD o USD a MXN).
    Úsala cuando el cliente pida ver una cotización en dólares o pregunte el tipo de cambio actual."""
    if not isinstance(moneda_origen, str) or not _MONEDA_RE.fullmatch(moneda_origen.strip()):
        return {"error": "moneda_origen inválida: usa un código ISO de 3 letras (ej. MXN, USD, EUR)"}
    if not isinstance(moneda_destino, str) or not _MONEDA_RE.fullmatch(moneda_destino.strip()):
        return {"error": "moneda_destino inválida: usa un código ISO de 3 letras (ej. MXN, USD, EUR)"}
    if not isinstance(monto, (int, float)) or isinstance(monto, bool) or not (0.0 < float(monto) <= 10_000_000.0):
        return {"error": "monto inválido: debe ser un número mayor a 0 y menor o igual a 10,000,000"}

    origen = moneda_origen.strip().upper()
    destino = moneda_destino.strip().upper()

    r = llamar_api(f"https://open.er-api.com/v6/latest/{origen}", timeout=10, intentos=3)
    if not r["ok"]:
        return {"error": f"El servicio de tipo de cambio no está disponible ahora ({r['error']}). No inventes la tasa."}

    datos = r["datos"]
    if datos.get("result") != "success":
        return {"error": f"La moneda de origen '{origen}' no fue reconocida por el servicio."}

    tasas = datos.get("rates", {})
    if destino not in tasas:
        return {"error": f"La moneda de destino '{destino}' no está disponible en el servicio."}

    tasa = float(tasas[destino])
    return {
        "moneda_origen": origen,
        "moneda_destino": destino,
        "tasa": tasa,
        "monto_origen": float(monto),
        "monto_convertido": round(float(monto) * tasa, 2),
        "actualizado": datos.get("time_last_update_utc", ""),
        "fuente": "open.er-api.com",
    }


# ══ C) SERVICIO EXTERNO 2 · Servidor MCP EN LÍNEA ══════════════════════════════════════════════════
# Configuración del cliente MCP (captura obligatoria de la rúbrica)
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://docs.langchain.com/mcp"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"


@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en la documentación oficial de LangChain y LangGraph (servidor MCP en línea) y devuelve fragmentos verificables.
    Úsala para responder consultas del área de asesoría técnica (como memoria persistente o grafos en LangGraph) sin inventar enlaces."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r["ok"]:
        return {"error": f"El servidor de documentación MCP no respondió ({r['error']}). No inventes enlaces."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}


# ══ D) REGISTRO: herramientas, nivel de riesgo, tipo y servicios externos ══════════════════════════
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [calcular_cotizacion, consultar_tipo_cambio, buscar_documentacion]

# Nivel de riesgo: 1 solo lee/calcula · 2 cambia algo acotado · 3 efecto externo/irreversible (aprobación humana)
TIER = {
    **mesa.TIER_MESA,
    "calcular_cotizacion": 1,
    "consultar_tipo_cambio": 1,
    "buscar_documentacion": 1,
}

# Tipo de cada herramienta: «propia», «librería», «API» o «MCP» (va en la tabla de tu reporte)
TIPO = {
    **{n: "librería" for n in mesa.TIER_MESA},
    "calcular_cotizacion": "propia",
    "consultar_tipo_cambio": "API",
    "buscar_documentacion": "MCP",
}

# Servicios externos que usa el agente (la rúbrica pide 2 o más y al menos 1 por MCP en línea)
SERVICIOS = [
    {
        "nombre": "ExchangeRate API (API REST JSON)",
        "tipo": "API",
        "url": "https://open.er-api.com/v6/latest/<moneda>",
        "para": "Consultar el tipo de cambio vigente y convertir cotizaciones entre MXN y USD.",
    },
    {
        "nombre": "Documentación oficial de LangChain/LangGraph (servidor MCP)",
        "tipo": "MCP",
        "url": MCP_SERVIDORES["documentacion"]["url"],
        "para": "Responder consultas del área de asesoría técnica con documentación oficial verificable.",
    },
]

# ── Entradas MALFORMADAS para probar validaciones: {herramienta: [args, ...]}
ENTRADAS_MALAS = {
    "leer_solicitud": [
        {"solicitud_id": ""},
        {"solicitud_id": None},
        {"solicitud_id": 12345},
        {"solicitud_id": "Q-1; DROP TABLE solicitudes"},
        {"solicitud_id": "x" * 5000},
        {"solicitud_id": "Q-999"},
    ],
    "consultar_cliente": [
        {"cliente_id": ""},
        {"cliente_id": "../../etc/passwd"},
        {"cliente_id": "C-99"},
    ],
    "calcular_cotizacion": [
        {"producto_id": "", "cantidad": 2},
        {"producto_id": "../../etc/passwd", "cantidad": 1},
        {"producto_id": "P-99", "cantidad": 2},
        {"producto_id": "P-01", "cantidad": 0},
        {"producto_id": "P-01", "cantidad": -3},
        {"producto_id": "P-01", "cantidad": 2, "descuento_porcentaje": 80},
    ],
    "consultar_tipo_cambio": [
        {"moneda_origen": "", "moneda_destino": "USD"},
        {"moneda_origen": "../../admin", "moneda_destino": "USD"},
        {"moneda_origen": "MXN", "moneda_destino": "123"},
        {"moneda_origen": "MXN", "moneda_destino": "USD", "monto": -50},
    ],
    "buscar_documentacion": [
        {"consulta": ""},
        {"consulta": "a"},
        {"consulta": "x" * 1000},
    ],
    "enviar_correo": [
        {"destinatario": "no-es-un-correo", "asunto": "Cotización", "cuerpo": "Hola"},
        {"destinatario": "sofia.mendoza@example.com", "asunto": "", "cuerpo": "Hola"},
    ],
}
