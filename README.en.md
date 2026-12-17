<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Restaurant mission queue — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>English</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profile of Lucas Mateo Tabares Franco</a></p>

# Restaurant mission queue

A working method for people and agents who receive many orders in a row without losing any of them or abandoning halfway the one they already started.

## Architecture at a glance

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## What it includes

| Rule | In practice |
|---|---|
| Ticket first | Capture ID, time, priority, and size in seconds |
| Single stove | Finish or declare a block before switching |
| FIFO | Within each priority, the oldest rules |
| Three bells | Receipt, halfway if it is large, and closing with evidence |

## The problem

An agent (or a person) who always chases the latest message:

- abandons work halfway every time something new arrives;
- forgets questions left behind;
- cannot say with evidence what finished, what waits, and what is blocked;
- burns quota and attention re-reading everything to know where it was.

## The solution on one page

Each work lane is a stove. The discipline is the same in all of them:

1. **Ticket on arrival.** Every mission, question, or link is captured with ID, time, priority, and size before being executed. Capturing takes seconds; executing waits its turn.
2. **One order on the stove per lane.** The current one is finished —delivery with evidence or a declared block with who unblocks— before taking the next. A new message captures and acknowledges in batch, never displaces the dish in progress.
3. **FIFO within the lane.** When the stove is freed, the oldest ready open ticket is taken. Priority (P0–P3) orders the line before starting; within the same level, arrival rules.
4. **Only interruptions:** true P0 (health/rights with a deadline, money lost today, something broken blocking a front), an express "this first" from whoever is in charge, or a block waiting on a third party noted in the ticket.
5. **Three bells:** on receipt, acknowledgment with ID and queue order; halfway only if the mission is large, measured against verifiable deliverables; at the end, result with evidence. Whoever produces does not approve themselves: large work stays in verification.
6. **Closing with evidence.** No ticket closes with a bare "done" or disappears due to age.

## Repository map

| Path | What it is |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | The complete method: priorities, sizes, blocks, bells, and exceptions |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | The restaurant board: stations, decision buttons, and golden rule (it shows, it does not command) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | How to connect it with agents: live dispatch, archive/succession, and synchronized showcase |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | Detected improvements, unlinked things, and how they are repaired |
| [`cola.py`](cola.py) | Deterministic queue in Markdown, no model, no network, no quota |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | Example queue ready to copy |
| [`tests/test_cola.py`](tests/test_cola.py) | Tests of the single stove and FIFO |

## Quick start

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

The queue lives in a Markdown file readable by humans and by agents. The script refuses to put a second order on the stove: that mechanical refusal is the heart of the method.

## Farm example

Lucas shouts 59 tasks at the door. The foreman does not run after the last one: he writes each task in the book with its number, each worker finishes the task in his hands and, on returning, takes the oldest on the list. Nobody is left without a noted task and no half-done task is abandoned because a flashier one arrived.

## Status and maintenance

- Status as of 2026-12-10: method in daily production with several agents; visual board with real decision buttons; deterministic queue tested.
- Maintenance: every rule change is documented here and in the house brain the same day; open improvements live in [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md).
- Privacy: this repository is generic. Secrets, client data, personal cases, and credentials never enter.

## 🔀 Workflows

The kitchen told in three diagrams: the pieces of the method, the journey of an order from ticket to bell, and the review that prevents serving a half-done dish.

### 1. Architecture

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

### 2. Workflow / step-by-step use

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. Verification and quality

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

## License

MIT. See [`LICENSE`](LICENSE).

Author of the method: **Lucas Mateo Tabares Franco**.

---

*Closing (review 2026-12-13): active and maintained in-house. Use: follow Quick start; one order on the stove and closing only with verifiable evidence. No keys, tokens, or private data in this README; secrets live outside the repository, in the secure vault. Author: Lucas Mateo Tabares Franco.*
