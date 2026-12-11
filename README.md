<p align="center"><img src="assets/readme-hero.svg" alt="Cola restaurante de misiones — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Español</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# Cola restaurante de misiones

Método de trabajo para personas y agentes que reciben muchas órdenes seguidas sin perder ninguna ni abandonar a medias la que ya empezaron.

## Arquitectura en una mirada

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## Qué incluye

| Regla | En la práctica |
|---|---|
| Ticket primero | Capturar ID, hora, prioridad y tamaño en segundos |
| Fogón único | Terminar o declarar bloqueo antes de cambiar |
| FIFO | Dentro de cada prioridad manda el más viejo |
| Tres campanadas | Recibo, mitad si es grande y cierre con evidencia |

## El problema

Un agente (o una persona) que persigue siempre el último mensaje:

- abandona trabajo a medias cada vez que llega algo nuevo;
- olvida preguntas que quedaron detrás;
- no puede decir con evidencia qué terminó, qué espera y qué está bloqueado;
- quema cuota y atención releyendo todo para saber dónde iba.

## La solución en una página

Cada carril de trabajo es un fogón. La disciplina es la misma en todos:

1. **Ticket al llegar.** Toda misión, pregunta o enlace se captura con ID, hora, prioridad y tamaño antes de ejecutarse. Capturar toma segundos; ejecutar espera su turno.
2. **Un pedido en el fogón por carril.** Se termina el actual —entrega con evidencia o bloqueo declarado con quién desbloquea— antes de tomar el siguiente. Un mensaje nuevo captura y acusa por lote, nunca desplaza el plato en curso.
3. **FIFO dentro del carril.** Al liberar el fogón se toma el ticket abierto más viejo listo. La prioridad (P0–P3) ordena la fila antes de empezar; dentro del mismo nivel manda la llegada.
4. **Únicas interrupciones:** P0 verdadero (salud/derecho con vencimiento, dinero que se pierde hoy, algo roto que bloquea un frente), «primero esto» expreso de quien manda, o bloqueo esperando a un tercero anotado en el ticket.
5. **Tres campanadas:** al recibir, acuse con ID y orden de cola; a la mitad solo si la misión es grande, medida contra entregables verificables; al acabar, resultado con evidencia. Quien produce no se aprueba: lo grande queda en verificación.
6. **Cierre con evidencia.** Ningún ticket cierra con «listo» a secas ni desaparece por antigüedad.

## Mapa del repositorio

| Ruta | Qué es |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | El método completo: prioridades, tamaños, bloqueos, campanadas y excepciones |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | El tablero restaurante: estaciones, botones de decisión y regla de oro (muestra, no manda) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | Cómo conectarlo con agentes: despacho vivo, archivo/sucesión y vitrina sincronizada |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | Mejoras detectadas, cosas sin enlazar y cómo se reparan |
| [`cola.py`](cola.py) | Cola determinista en Markdown, sin modelo, sin red, sin cuota |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | Cola de ejemplo lista para copiar |
| [`tests/test_cola.py`](tests/test_cola.py) | Pruebas del fogón único y del FIFO |

## Uso rápido

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

La cola vive en un archivo Markdown legible por humanos y por agentes. El script rechaza meter un segundo pedido en el fogón: esa negativa mecánica es el corazón del método.

## Ejemplo de finca

Lucas grita 59 labores en la puerta. El mayordomo no corre detrás de la última: anota cada labor en el libro con su número, cada peón termina la labor que tiene en las manos y al volver toma la más vieja de la lista. Nadie se queda sin labor anotada y ninguna labor a medias se abandona porque llegó otra más llamativa.

## Estado y mantenimiento

- Estado al 2026-12-10: método en producción diaria con varios agentes; tablero visual con botones reales de decisión; cola determinista probada.
- Mantenimiento: todo cambio de regla se documenta aquí y en el cerebro de la casa el mismo día; las mejoras abiertas viven en [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md).
- Privacidad: este repositorio es genérico. Nunca entran secretos, datos de clientes, casos personales ni credenciales.

## Licencia

MIT. Ver [`LICENSE`](LICENSE).

Autor del método: **Lucas Mateo Tabares Franco**.
