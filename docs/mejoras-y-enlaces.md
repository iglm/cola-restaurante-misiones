# Mejoras detectadas y cosas sin enlazar

Auditoría del 2026-12-10 sobre el tablero vivo y sus fuentes. Cada ítem: qué falta, por qué importa y cómo se repara.

## Sin enlazar (el tablero no refleja la fuente real)

1. **Estación «En verificación» ausente en el tablero.** Hoy un ticket pasa de fogón a servida con «Acabé», pero el método exige verificación de otro. Reparación: cuarta estación; «Acabé» mueve a En verificación y solo el verificador sella Servida.
2. **Equipo incompleto.** El tablero solo representaba a un agente conectado; faltan los demás trabajadores, su último latido, WIP, bloqueo y vencimiento. Reparación: sección Equipo alimentada desde estados reales.
3. **Sincronización manual.** Los tickets se cuelgan por acción manual y pueden divergir de la cola real del agente. Reparación: sincronización determinista desde la cola de despacho y el archivo, con foto fechada y marca de dato viejo.
4. **Decisiones y mensajes sin acuse de lectura.** Quien manda decide en el tablero, pero el agente no confirma que lo vio. Reparación: campanada automática «decisión recibida» al leerla el agente, y decisión ligada al ticket con enlace a evidencia.
5. **Bloqueos sin sección propia.** Un ticket bloqueado se ve igual que uno en cola. Reparación: sección Bloqueos con código, dueño, desde cuándo y quién desbloquea.
6. **Salud del sistema invisible.** Timbre, espejo, servidor y manifiestos no se ven en el tablero. Reparación: franja de salud con última sincronización y estado de cada fuente.

## Mejoras de animación y uso

7. Animaciones de estado descritas en [`tablero-visual.md`](tablero-visual.md): entrada de ticket, vuelo al fogón, llama, sello SERVIDA, muñequitos que reaccionan y respeto a `prefers-reduced-motion`.
8. Filtro por agente y por prioridad, y búsqueda por ID de ticket.
9. Contador de edad del ticket más viejo en cola: si supera el umbral, alerta visual (nadie se queda sin comer, y se nota).
10. Exportar la foto del tablero a Markdown para pegarla en el archivo/sucesión.

## Regla de cierre de esta lista

Un ítem se tacha solo con evidencia en destino: tablero actualizado y verificado por uso, no por leer código.
