<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Restaurant-Warteschlange für Missionen — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Deutsch</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil von Lucas Mateo Tabares Franco</a></p>

# Restaurant-Warteschlange für Missionen

Arbeitsmethode für Personen und Agenten, die viele Befehle hintereinander erhalten, ohne einen zu verlieren oder den bereits begonnenen halbfertig aufzugeben.

## Architektur auf einen Blick

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## Was sie enthält

| Regel | In der Praxis |
|---|---|
| Zuerst das Ticket | ID, Uhrzeit, Priorität und Größe in Sekunden erfassen |
| Ein einziger Herd | Fertigstellen oder Blockade erklären, bevor gewechselt wird |
| FIFO | Innerhalb jeder Priorität bestimmt das Älteste |
| Drei Glocken | Empfang, Halbzeit, wenn es groß ist, und Abschluss mit Beleg |

## Das Problem

Ein Agent (oder eine Person), der immer der letzten Nachricht nachjagt:

- gibt Arbeit halbfertig auf, jedes Mal, wenn etwas Neues ankommt;
- vergisst Fragen, die dahinter zurückblieben;
- kann nicht mit Beleg sagen, was fertig wurde, was wartet und was blockiert ist;
- verbrennt Kontingent und Aufmerksamkeit beim Alles-nochmal-Lesen, um zu wissen, wo er war.

## Die Lösung auf einer Seite

Jede Arbeitsspur ist ein Herd. Die Disziplin ist in allen dieselbe:

1. **Ticket bei Ankunft.** Jede Mission, Frage oder jeder Link wird mit ID, Uhrzeit, Priorität und Größe erfasst, bevor sie ausgeführt wird. Erfassen dauert Sekunden; Ausführen wartet seine Reihe ab.
2. **Eine Bestellung auf dem Herd pro Spur.** Die aktuelle wird fertiggestellt —Lieferung mit Beleg oder erklärte Blockade mit Angabe, wer entblockt—, bevor die nächste genommen wird. Eine neue Nachricht erfasst und bestätigt im Stapel, verdrängt niemals das laufende Gericht.
3. **FIFO innerhalb der Spur.** Wird der Herd frei, wird das älteste bereite offene Ticket genommen. Die Priorität (P0–P3) ordnet die Reihe vor dem Beginn; innerhalb derselben Stufe bestimmt die Ankunft.
4. **Einzige Unterbrechungen:** echtes P0 (Gesundheit/Recht mit Frist, Geld, das heute verloren geht, etwas Kaputtes, das eine Front blockiert), ausdrückliches „zuerst dies“ von dem, der befiehlt, oder Blockade im Warten auf einen im Ticket notierten Dritten.
5. **Drei Glocken:** beim Empfang Bestätigung mit ID und Reihenfolge; zur Halbzeit nur, wenn die Mission groß ist, gemessen an verifizierbaren Liefergegenständen; am Ende Ergebnis mit Beleg. Wer produziert, genehmigt sich nicht selbst: Großes bleibt in Verifikation.
6. **Abschluss mit Beleg.** Kein Ticket schließt mit einem bloßen „fertig“ oder verschwindet durch Alter.

## Repository-Karte

| Pfad | Was es ist |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | Die vollständige Methode: Prioritäten, Größen, Blockaden, Glocken und Ausnahmen |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | Das Restaurant-Board: Stationen, Entscheidungsknöpfe und goldene Regel (es zeigt, es befiehlt nicht) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | Wie man es mit Agenten verbindet: lebendige Verteilung, Archiv/Nachfolge und synchronisiertes Schaufenster |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | Erkannte Verbesserungen, unverknüpfte Dinge und wie sie repariert werden |
| [`cola.py`](cola.py) | Deterministische Warteschlange in Markdown, ohne Modell, ohne Netz, ohne Kontingent |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | Beispiel-Warteschlange, bereit zum Kopieren |
| [`tests/test_cola.py`](tests/test_cola.py) | Tests des einzigen Herdes und des FIFO |

## Schnellstart

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

Die Warteschlange lebt in einer Markdown-Datei, lesbar für Menschen und für Agenten. Das Skript weigert sich, eine zweite Bestellung auf den Herd zu setzen: Diese mechanische Weigerung ist das Herz der Methode.

## Hofbeispiel

Lucas ruft 59 Arbeiten an der Tür. Der Verwalter rennt nicht der letzten nach: Er notiert jede Arbeit mit ihrer Nummer ins Buch, jeder Arbeiter beendet die Arbeit in seinen Händen und nimmt bei der Rückkehr die älteste der Liste. Niemand bleibt ohne notierte Arbeit und keine halbfertige Arbeit wird aufgegeben, weil eine auffälligere ankam.

## Stand und Pflege

- Stand am 2026-12-10: Methode in täglicher Produktion mit mehreren Agenten; visuelles Board mit echten Entscheidungsknöpfen; deterministische Warteschlange getestet.
- Pflege: Jede Regeländerung wird hier und im Hausgehirn am selben Tag dokumentiert; offene Verbesserungen leben in [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md).
- Privatsphäre: Dieses Repository ist generisch. Niemals gelangen Geheimnisse, Kundendaten, persönliche Fälle oder Zugangsdaten hinein.

## 🔀 Arbeitsabläufe

Die Küche, erzählt in drei Diagrammen: die Stücke der Methode, die Reise einer Bestellung vom Ticket zur Glocke und die Prüfung, die verhindert, ein halbfertiges Gericht zu servieren.

### 1. Architektur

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

### 2. Arbeitsablauf / Nutzung Schritt für Schritt

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. Verifikation und Qualität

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
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn es dir nützlich ist und du die Arbeit von Lucas Mateo Tabares Franco unterstützen möchtest, kannst du freiwillig spenden. Eine Spende ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder keinen Support und ändert die Lizenz nicht.

- **Binance Pay ID (Binance-UID):** `73300140`

<details>
<summary>Kryptowährungs-Spende</summary>

- **USDT (BEP20- / BNB-Smart-Chain-Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwende nur das für jeden Vermögenswert angegebene Netzwerk; das Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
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

## Lizenz

MIT. Siehe [`LICENSE`](LICENSE).

Autor der Methode: **Lucas Mateo Tabares Franco**.

---

*Abschluss (Überprüfung 2026-12-13): aktiv und vom Haus gepflegt. Nutzung: Schnellstart folgen; eine Bestellung auf dem Herd und Abschluss nur mit verifizierbarem Beleg. Keine Schlüssel, Token oder privaten Daten in diesem README; Geheimnisse leben außerhalb des Repositorys im sicheren Tresor. Autor: Lucas Mateo Tabares Franco.*
