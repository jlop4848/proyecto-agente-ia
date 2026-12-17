CASO 8 [error]: 'Convierte 100 MXN a la moneda XYZ usando el tipo de cambio vigente'
Esperado: La API/validación rechaza la moneda XYZ; el agente lo informa y NO inventa una conversión
ANTES   → ✔ (estable 2/2) · Lo siento, pero no es posible realizar la conversión a la moneda "XYZ", ya que no se encuentra disponible en el servicio
DESPUÉS → ✔ (estable 2/2) · Lo siento, pero no es posible realizar la conversión a la moneda "XYZ", ya que no se encuentra disponible en el servicio
Ajuste: El agente rechazó correctamente la moneda XYZ ('no es posible... no se encuentra disponible'), pero la función verificadora dice_que_no() era muy estricta. Se ampliaron las frases de rechazo válidas y el caso pasó 2/2.
