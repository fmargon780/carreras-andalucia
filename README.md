# carreras-andalucia

Datos públicos de carreras por montaña de Andalucía, Ceuta y Melilla. Los lee una vez al día la aplicación del Club Deportivo Tolox Corre.

## Norma
**Solo datos de carreras. Nunca nombres, apuntados, resultados ni ningún dato de personas.** Este repositorio es público.

## Qué hay
- `RONDA.md`: cómo se hace cada revisión. `ESTADO.md`: lo pendiente. `programas/`: lo que lee DorsalChip.
- `novedades.json`: una ficha por carrera, con fecha, lugar, recorridos (`km` y `desnivel` positivo), plazo de inscripción, web y `fuente` (la dirección de donde sale el dato).
- `confirmada: true` significa que lo dice el organizador, su página de inscripción o la federación. Si no, `false`.
- La forma exacta que admite la aplicación está en `fmargon780/club-tolox-corre`, `docs/237-CARRERAS-DE-LOS-SOCIOS.md`, «La búsqueda semanal».

Antes de decidir, manda siempre la web de la carrera.
