<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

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

## 🔀 Flujos de trabajo

La cocina contada en tres diagramas: las piezas del método, el recorrido de un pedido desde el ticket hasta la campanada, y la revisión que evita servir un plato a medias.

### 1. Arquitectura

```mermaid
flowchart TB
  A["Tickets que llegan"] --> B["Cola por prioridad y antigüedad"]
  B --> C["Un fogón por carril de trabajo"]
  C --> D["Entrega con evidencia"]
  D --> E["Campanada de cierre"]
  C --> F["Bloqueo declarado, nunca silencio"]
  B --> G["Tablero visible para decidir"]
  F --> G
```

### 2. Flujo de trabajo / uso paso a paso

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. Verificación y calidad

```mermaid
flowchart TB
  A["Pedido listo según el productor"] --> B{"¿Lo revisa alguien distinto?"}
  B -->|No| C["No se sirve: falta verificador"]
  C --> A
  B -->|Sí| D["Verificador comprueba la evidencia de cierre"]
  D --> E{"¿Cumple lo pedido en el ticket?"}
  E -->|Sí| F["Campanada final y siguiente pedido"]
  E -->|No| G["Vuelve al fogón con la corrección anotada"]
  G --> A
```

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>

## Licencia

MIT. Ver [`LICENSE`](LICENSE).

Autor del método: **Lucas Mateo Tabares Franco**.

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Uso rápido; un pedido en el fogón y cierre solo con evidencia verificable. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*
