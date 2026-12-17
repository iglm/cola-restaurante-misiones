<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Ресторанная очередь миссий — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Русский</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Профиль Lucas Mateo Tabares Franco</a></p>

# Ресторанная очередь миссий

Метод работы для людей и агентов, которые получают много приказов подряд, не теряя ни одного и не бросая на полпути уже начатый.

## Архитектура одним взглядом

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## Что включает

| Правило | На практике |
|---|---|
| Сначала билет | Захватить ID, время, приоритет и размер за секунды |
| Одна плита | Закончить или объявить блокировку, прежде чем переключаться |
| FIFO | Внутри каждого приоритета командует самый старый |
| Три звонка | Получение, середина, если большое, и закрытие с доказательством |

## Проблема

Агент (или человек), который всегда гонится за последним сообщением:

- бросает работу на полпути каждый раз, когда приходит что-то новое;
- забывает вопросы, оставшиеся позади;
- не может сказать с доказательством, что закончилось, что ждёт и что заблокировано;
- сжигает квоту и внимание, перечитывая всё, чтобы знать, где он был.

## Решение на одной странице

Каждая рабочая полоса — плита. Дисциплина во всех одна:

1. **Билет по прибытии.** Каждая миссия, вопрос или ссылка захватывается с ID, временем, приоритетом и размером до исполнения. Захват занимает секунды; исполнение ждёт своей очереди.
2. **Один заказ на плите на полосу.** Текущий заканчивают —доставка с доказательством или объявленная блокировка с тем, кто разблокирует— прежде чем взять следующий. Новое сообщение захватывает и подтверждает пакетно, никогда не вытесняет блюдо в процессе.
3. **FIFO внутри полосы.** Когда плита освобождается, берут самый старый готовый открытый билет. Приоритет (P0–P3) упорядочивает очередь до начала; внутри того же уровня командует прибытие.
4. **Единственные прерывания:** настоящий P0 (здоровье/право со сроком, деньги, теряемые сегодня, что-то сломанное, блокирующее фронт), явное «сначала это» от того, кто командует, или блокировка в ожидании третьего лица, отмеченная в билете.
5. **Три звонка:** при получении подтверждение с ID и порядком очереди; в середине только если миссия большая, измеренная по проверяемым результатам; в конце результат с доказательством. Кто производит, не одобряет себя: большое остаётся в проверке.
6. **Закрытие с доказательством.** Ни один билет не закрывается голым «готово» и не исчезает по давности.

## Карта репозитория

| Путь | Что это |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | Полный метод: приоритеты, размеры, блокировки, звонки и исключения |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | Ресторанная доска: станции, кнопки решений и золотое правило (показывает, не командует) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | Как подключить к агентам: живое распределение, архив/преемственность и синхронизированная витрина |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | Обнаруженные улучшения, несвязанные вещи и как они чинятся |
| [`cola.py`](cola.py) | Детерминированная очередь в Markdown, без модели, без сети, без квоты |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | Пример очереди, готовый к копированию |
| [`tests/test_cola.py`](tests/test_cola.py) | Тесты одной плиты и FIFO |

## Быстрый старт

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

Очередь живёт в файле Markdown, читаемом людьми и агентами. Скрипт отказывается ставить второй заказ на плиту: этот механический отказ — сердце метода.

## Фермерский пример

Lucas кричит 59 работ у двери. Управляющий не бежит за последней: он записывает каждую работу в книгу с её номером, каждый работник заканчивает работу в своих руках и, вернувшись, берёт самую старую из списка. Никто не остаётся без записанной работы, и ни одна работа на полпути не бросается из-за того, что пришла более броская.

## Состояние и поддержка

- Состояние на 2026-12-10: метод в ежедневном производстве с несколькими агентами; визуальная доска с настоящими кнопками решений; детерминированная очередь проверена.
- Поддержка: каждое изменение правила документируется здесь и в мозге дома в тот же день; открытые улучшения живут в [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md).
- Приватность: этот репозиторий общий. Секреты, данные клиентов, личные случаи и учётные данные никогда не входят.

## 🔀 Рабочие процессы

Кухня, рассказанная в трёх диаграммах: части метода, путешествие заказа от билета до звонка и проверка, которая предотвращает подачу блюда наполовину.

### 1. Архитектура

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

### 2. Рабочий процесс / пошаговое использование

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. Проверка и качество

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
## Поддержать этот проект

Этот проект бесплатен и имеет открытый исходный код по своей лицензии и останется таким. Если он полезен вам и вы хотите поддержать работу Lucas Mateo Tabares Franco, вы можете сделать добровольное пожертвование. Пожертвование не требуется для использования, не покупает функции или поддержку и не меняет лицензию.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Пожертвование криптовалютой</summary>

- **USDT (сеть BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (сеть Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (сеть Tron / TRC20; минимальный депозит >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Используйте только сеть, указанную для каждого актива; отправка по другой сети может привести к потере средств.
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

## Лицензия

MIT. См. [`LICENSE`](LICENSE).

Автор метода: **Lucas Mateo Tabares Franco**.

---

*Закрытие (проверка 2026-12-13): активен и поддерживается домом. Использование: следовать «Быстрому старту»; один заказ на плите и закрытие только с проверяемым доказательством. Никаких ключей, токенов и приватных данных в этом README; секреты живут вне репозитория, в безопасном хранилище. Автор: Lucas Mateo Tabares Franco.*
