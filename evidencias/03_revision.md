El código proporcionado cumple con los requisitos especificados:

1. **Requisito:** Se ha agregado una prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError.
   - El código maneja correctamente las prioridades y lanza un ValueError si se intenta agregar una prioridad no válida.

2. **Requisito:** Se ha creado la función `filtrar_por_prioridad(tareas, prioridad)` para filtrar tareas por prioridad.
   - La función verifica si la prioridad es válida y devuelve las tareas que coinciden con la prioridad especificada.

3. **Requisito:** Se han conservado las funciones `agregar(tareas, titulo)` y `pendientes(tareas)`.
   - Estas se mantienen y funcionan correctamente sin modificaciones.

4. **Requisito:** Se han agregado pruebas válidas, inválidas y de regresión.
   - Las pruebas cubren varios escenarios, incluyendo validación de prioridades, funciones básicas, filtrado por prioridad y regresión en la función `pendientes`.

El resultado de las pruebas indica que todos los test han pasado correctamente, lo que confirma que el código cumple con los requisitos especificados.