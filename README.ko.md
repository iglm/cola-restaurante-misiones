<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="레스토랑 미션 큐 — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>한국어</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco의 프로필</a></p>

# 레스토랑 미션 큐

많은 명령을 연달아 받는 사람과 에이전트를 위한 작업 방법으로, 어느 것도 잃지 않고 이미 시작한 것을 중간에 버리지 않습니다.

## 한눈에 보는 아키텍처

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## 포함하는 것

| 규칙 | 실제로는 |
|---|---|
| 티켓 먼저 | ID, 시간, 우선순위, 크기를 몇 초 만에 기록 |
| 화덕 하나 | 바꾸기 전에 끝내거나 차단을 선언 |
| FIFO | 각 우선순위 안에서는 가장 오래된 것이 우선 |
| 세 번의 종 | 수령, 크면 중간, 증거와 함께 종료 |

## 문제

항상 최신 메시지를 쫓는 에이전트(또는 사람)는:

- 새로운 것이 도착할 때마다 일을 중간에 버립니다;
- 뒤에 남은 질문을 잊습니다;
- 무엇이 끝났고, 무엇이 기다리며, 무엇이 차단되었는지 증거로 말할 수 없습니다;
- 어디까지 갔는지 알기 위해 모두 다시 읽으며 할당량과 주의를 태웁니다.

## 한 페이지의 해결책

각 작업 레인은 화덕입니다. 규율은 모두 같습니다:

1. **도착 시 티켓.** 모든 미션, 질문, 링크는 실행 전에 ID, 시간, 우선순위, 크기로 기록됩니다. 기록은 몇 초면 되고, 실행은 차례를 기다립니다.
2. **레인마다 화덕 위 주문 하나.** 현재 것을 끝낸 뒤—증거와 함께 납품하거나 누가 해제하는지와 함께 차단을 선언—다음 것을 잡습니다. 새 메시지는 기록하고 묶어서 확인하며, 진행 중인 접시를 결코 밀어내지 않습니다.
3. **레인 안 FIFO.** 화덕이 비면 준비된 가장 오래된 열린 티켓을 잡습니다. 우선순위(P0–P3)가 시작 전에 줄을 정하고, 같은 수준 안에서는 도착이 우선합니다.
4. **유일한 중단:** 진짜 P0(기한 있는 건강/권리, 오늘 잃는 돈, 전선을 차단하는 고장), 지휘자의 명시적인 «이것 먼저», 또는 티켓에 적힌 제3자 대기 차단.
5. **세 번의 종:** 수령 시 ID와 큐 순서로 확인; 미션이 클 때만 중간에, 검증 가능한 산출물로 측정; 끝날 때 증거와 함께 결과. 제작자는 자신을 승인하지 않습니다: 큰 것은 검증에 남습니다.
6. **증거와 함께 종료.** 어떤 티켓도 맨 «완료»로 닫히거나 오래되어 사라지지 않습니다.

## 저장소 지도

| 경로 | 그것이 무엇인가 |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | 완전한 방법: 우선순위, 크기, 차단, 종, 예외 |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | 레스토랑 보드: 스테이션, 결정 버튼, 황금률(보여줄 뿐 명령하지 않음) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | 에이전트와 연결하는 법: 살아 있는 배분, 보관/계승, 동기화된 쇼케이스 |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | 감지된 개선, 연결되지 않은 것, 그리고 고치는 법 |
| [`cola.py`](cola.py) | Markdown의 결정적 큐, 모델 없음, 네트워크 없음, 할당량 없음 |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | 복사할 준비가 된 예시 큐 |
| [`tests/test_cola.py`](tests/test_cola.py) | 단일 화덕과 FIFO의 테스트 |

## 빠른 시작

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

큐는 인간과 에이전트가 읽을 수 있는 Markdown 파일에 삽니다. 스크립트는 두 번째 주문을 화덕에 올리는 것을 거부합니다: 그 기계적 거부가 방법의 심장입니다.

## 농장 예시

Lucas가 문에서 59가지 일을 외칩니다. 관리인은 마지막 것을 쫓지 않습니다: 각 일을 번호와 함께 장부에 적고, 각 일꾼은 손에 있는 일을 끝내며, 돌아오면 목록에서 가장 오래된 것을 잡습니다. 기록된 일이 없는 사람은 없고, 더 눈에 띄는 것이 왔다고 중간 일이 버려지지도 않습니다.

## 상태와 유지 관리

- 2026-12-10 기준 상태: 여러 에이전트와 일상 생산 중; 실제 결정 버튼이 있는 시각 보드; 결정적 큐 테스트됨.
- 유지 관리: 모든 규칙 변경은 같은 날 여기와 집안의 뇌에 기록됩니다; 열린 개선은 [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md)에 삽니다.
- 개인정보: 이 저장소는 범용입니다. 비밀, 고객 데이터, 개인 사례, 자격 증명은 결코 들어가지 않습니다.

## 🔀 워크플로

세 개의 다이어그램으로 말하는 주방: 방법의 조각들, 티켓에서 종까지 주문의 여정, 그리고 반쯤 된 접시를 내는 것을 막는 검토.

### 1. 아키텍처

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

### 2. 워크플로 / 단계별 사용

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. 검증과 품질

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
## 이 프로젝트 후원하기

이 프로젝트는 라이선스에 따라 무료 오픈 소스이며 앞으로도 그럴 것입니다. 유용하다고 느끼고 Lucas Mateo Tabares Franco의 작업을 후원하고 싶다면 자발적으로 기부할 수 있습니다. 기부는 사용 요건이 아니며, 기능이나 지원을 구매하지 않고, 라이선스를 변경하지 않습니다.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT (BEP20 / BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 네트워크; 최소 입금 >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용하세요. 다른 네트워크로 보내면 자금을 잃을 수 있습니다.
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

## 라이선스

MIT. [`LICENSE`](LICENSE) 참조.

방법의 저자: **Lucas Mateo Tabares Franco**.

---

*마무리(2026-12-13 검토): 활성 상태이며 집안에서 유지 관리합니다. 사용법: 빠른 시작을 따르세요; 화덕 위 주문 하나, 종료는 검증 가능한 증거가 있을 때만. 이 README에는 키, 토큰, 개인 데이터가 없습니다. 비밀은 저장소 밖 안전한 보관함에 있습니다. 저자: Lucas Mateo Tabares Franco.*
