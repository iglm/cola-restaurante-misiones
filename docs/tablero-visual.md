# Tablero visual restaurante

El tablero es la vitrina para quien manda: se ve de un vistazo qué espera, qué se cocina, qué espera verificación y qué ya se sirvió.

## Estaciones

1. **La cola** — tickets capturados esperando turno (FIFO).
2. **El fogón** — un pedido por carril, con cronómetro de estación.
3. **En verificación** — entregado por el productor, esperando cierre de otro. Separada de Servidas porque quien produce no se aprueba.
4. **Servidas** — cerradas con evidencia.

## Mesa de decisiones

Cada aprobación pendiente llega como tarjeta con sello «Tu palabra» y se resuelve con un toque: **Aprobar**, **Pedir cambio** o **Rechazar**, con nota opcional; si la decisión trae opciones, se aprueba tocando una. Las resueltas quedan visibles con Reabrir y Retirar. La pizarra «Decir algo» deja mensajes para todos o para un agente concreto.

## Campanadas

Recibí, mitad (solo misión grande) y acabé, cada una con su hora. La última campanada siempre visible arriba; el historial completo debajo.

## Animaciones con sentido

La animación no es adorno: comunica estado.

- El ticket **entra deslizándose** a La cola al capturarse.
- Al tocar «Recibí» el ticket **vuela al fogón** y la campana se balancea.
- La llama del fogón **parpadea** mientras hay plato en curso; si el plato lleva demasiado, cambia a tono de alerta.
- «Mitad» llena media barra del ticket con un barrido.
- «Acabé» sella el ticket como **SERVIDA** con golpe de sello y lo mueve a Servidas.
- Los muñequitos (chef con campana, mesero con tickets, cocinero en el fogón) reaccionan: el chef toca la campana en cada aviso, el mesero espera cuando la cola está vacía.
- Respetar `prefers-reduced-motion`: sin movimiento para quien lo pide, el estado se sigue leyendo por color y texto.

## Regla de oro

**El espacio muestra, no manda.** Si un ticket se mueve a mano en el tablero pero no cambia en la fuente real (cola del agente, archivo, sistema de despacho), el tablero miente. La sincronización debe ser determinista: leer las fuentes reales, publicar foto fechada y marcar los datos viejos como viejos.
