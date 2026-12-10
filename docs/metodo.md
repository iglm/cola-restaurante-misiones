# El método completo

## Prioridades

- **P0 — interrumpe todo:** salud o derecho con vencimiento, orden repetida, dinero que se pierde hoy, algo roto que bloquea un frente principal.
- **P1 — frentes principales declarados** por quien manda (máximo dos; si todo es P1, nada es P1).
- **P2 — trabajo en fondo con vencimiento** (misiones de trabajadores, entregas con fecha).
- **P3 — curiosidad y enlaces:** se verifican y se da veredicto, nunca desplazan una misión.

La prioridad ordena la fila **antes** de empezar. Una vez un pedido está en el fogón, solo lo interrumpe un P0 verdadero, un «primero esto» expreso o un bloqueo esperando a un tercero.

## Tamaños y campanadas

- **Corta:** dos campanadas — recibí y acabé con evidencia.
- **Grande:** tres campanadas — recibí, mitad (medida contra entregables verificables del plan, no contra el reloj) y acabé con evidencia. Si se bloquea antes de la mitad, el aviso de bloqueo reemplaza al de mitad.
- **Semáforo de planificación:** verde directo; amarillo plan corto con 3 riesgos; rojo maquinaria completa (prompt de misión verificable, plan por tandas, premortem con guardas, revisión en frío, aprobación de quien no produjo).

## Bloqueos

Un ticket bloqueado no desaparece ni se finge avanzando. Se declara con código, desde cuándo, quién desbloquea y siguiente acción. Códigos de ejemplo: `B-DATOS`, `B-FUENTE`, `B-ACCESO`, `B-CUOTA`, `B-DECISION`.

## Reglas que no cambian

- Quien produce no se aprueba: lo entregado queda **en verificación** hasta que otro lo cierra.
- Cierre solo con evidencia verificable en destino (archivo, enlace, hash, prueba), nunca «listo» a secas.
- Acuse por lote ante bombardeo: un solo mensaje dice qué está en el fogón y qué tickets entraron detrás.
- Silencio nocturno para el teléfono; el registro en tablero y archivo sigue igual.
- Lo sensible (salud, derecho, clientes, secretos) vive fuera de la cola compartida.

## Antipatrones

- Perseguir el último mensaje y abandonar el plato en curso.
- Tablero bonito pero falso: mover tickets a mano sin que cambie la fuente real.
- Doble mando: la misma misión reclamada por dos sistemas a la vez.
- Sondear la cola con un modelo quemando cuota cuando no hay trabajo: el aviso debe ser determinista (timbre firmado, script, cron sin modelo).
