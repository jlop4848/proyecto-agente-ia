| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Framework | LangGraph | LangChain create_agent | Se requiere pausa humana (interrupt), memoria persistente en SQLite y nodo guardado antes de ejecutar herramientas. |
| Memoria de corto plazo | SqliteSaver con thread_id | Reenviar el historial manualmente o usar MemorySaver en RAM | Permite reanudar ejecuciones pausadas y conserva el hilo tras un reinicio. |
| Memoria de largo plazo | SqliteStore por namespace de usuario | Archivo JSON manual sin integración | Separa preferencias por usuario y se inyecta automáticamente en el ciclo del agente. |
| Modelo LLM | Gemini (gemini-3.1-flash-lite, nivel gratuito) | Modelos comerciales de pago | Costo cero para el laboratorio y latencia adecuada (<30 s) trabajando con datos 100 % sintéticos. |
| Servicios externos | API REST pública (ExchangeRate) + MCP en línea (LangChain Docs) | Tipos de cambio fijos o documentación manual | Entrega tasas y documentación vigentes con manejo de timeout, reintentos y cero llaves expuestas. |