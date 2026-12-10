# Integración con agentes

Arquitectura híbrida probada en producción el 2026-12-10:

- **Despacho vivo (timbre + libro de labores):** un aviso firmado y mínimo despierta al agente solo si hay misión accionable; el agente reclama FIFO por dueño, con lease, y deja reporte en un workspace compartido en verificación. Esperar no gasta cuota: el sondeo es un script determinista, no un modelo.
- **Archivo y sucesión (GitHub):** normas, decisiones, estados, manifiestos e historial auditable. Si el servidor cae o un agente muere, el sucesor reconstruye desde el archivo. Capacidad no es mando: nadie se autoasciende por silencio o acceso técnico; el sucesor lo nombra quien manda.
- **Vitrina (tablero restaurante):** muestra cocina, equipo, decisiones, bloqueos, campanadas y salud del sistema, alimentada determinísticamente desde las dos fuentes anteriores.

Ejemplo de finca: el timbre y el libro de labores son de la cocina; el archivo guarda escrituras, planos y actas. Quitar el archivo porque el timbre suena bien sería perder la memoria. Seguir despertando peones revisando el archivo cada media hora, cuando ya hay timbre firmado, sería gastar cuota y tiempo.

## Qué queda obsoleto y qué no

Queda obsoleto, para agentes ya conectados con timbre, usar el sondeo del archivo como mecanismo principal para despertar y reclamar. No queda obsoleto el archivo como cerebro, respaldo y plan B.

## Migración segura por fases

1. Integrar el tablero en una sola vitrina sincronizada; ninguna misión se da por viva solo porque aparece en pantalla.
2. Piloto con un solo agente conectado por timbre, con puntero en el archivo. Una sola fuente manda para reclamar.
3. Sombra: medir latencia creación→reclamo, reclamos perdidos, reportes, cuota y recuperación ante caída.
4. Migrar uno por uno solo cuando cada agente despierte y reclame solo varias veces seguidas, sin duplicar, con reporte y verificación.
