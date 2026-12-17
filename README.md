# Asistente de Cotizaciones y Soporte Técnico de Tecnocómputo

## Problema
En el área de mostrador y atención digital de Tecnocómputo llegan solicitudes de cotización en lenguaje natural (sublimación, papelería, impresión 3D y asesoría técnica) con pedidos en pesos o dólares. Actualmente las cotizaciones se calculan a mano buscando precios en catálogo, revisando el tipo de cambio y redactando el correo uno por uno, lo que toma alrededor de 12 minutos por cliente y expone a errores de cálculo.

## Qué hace el agente
- Consulta el catálogo sintético de productos y calcula la cotización exacta en MXN y su equivalente en USD usando el tipo de cambio vigente (API REST)
- Responde consultas del área de asesoría técnica buscando en la documentación oficial mediante un servidor MCP en línea
- Envía la cotización formal por correo electrónico al cliente registrado que la solicitó **(requiere aprobación humana)**

## Qué NO hace
- No procesa pagos, cobros ni reembolsos.
- No cotiza productos ni servicios que no estén registrados en el catálogo.
- No envía correos a direcciones que no pertenezcan a clientes registrados ni sin aprobación humana.
- No inventa precios, tipos de cambio ni enlaces técnicos cuando un servicio externo falla.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| ExchangeRate API (API REST JSON) | API | Consultar el tipo de cambio vigente y convertir cotizaciones entre MXN y USD. |
| Documentación oficial de LangChain/LangGraph (servidor MCP) | MCP | Responder consultas del área de asesoría técnica con documentación oficial verificable. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
