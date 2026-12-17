| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_catalogo | librería | 1 | — | Lista todos los productos y servicios disponibles en el catálogo con s |
| listar_solicitudes | librería | 1 | — | Lista las solicitudes de cotización pendientes (id, asunto y cliente). |
| leer_solicitud | librería | 1 | solicitud_id | Lee el contenido completo de una solicitud de cotización por su id (po |
| consultar_cliente | librería | 1 | cliente_id | Consulta la ficha de un cliente registrado por su id (por ejemplo C-01 |
| registrar_cotizacion | librería | 2 | solicitud_id, resumen | Guarda el resumen de la cotización en la solicitud indicada y la marca |
| enviar_correo | librería | 3 | destinatario, asunto, cuerpo | Envía un correo electrónico con la cotización formal al cliente (simul |
| calcular_cotizacion | propia | 1 | producto_id, cantidad, descuento_porcentaje | Calcula la cotización exacta en MXN (subtotal, descuento, IVA 16% y to |
| consultar_tipo_cambio | API | 1 | moneda_origen, moneda_destino, monto | Consulta el tipo de cambio vigente en una API REST pública y convierte |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación oficial de LangChain y LangGraph (servidor M |