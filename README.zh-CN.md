<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="餐厅式任务队列 — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>中文简体</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco 的个人资料</a></p>

# 餐厅式任务队列

一种工作方法，适用于接连收到许多命令的人和智能体：不丢失任何一个，也不半途放弃已经开始的那个。

## 一眼看懂架构

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## 包含什么

| 规则 | 实践中 |
|---|---|
| 先开票 | 在几秒内记录 ID、时间、优先级和大小 |
| 单个炉灶 | 切换前先完成或声明阻塞 |
| FIFO | 每个优先级内，最旧的优先 |
| 三次铃声 | 收到时、大的任务过半时、带证据关闭时 |

## 问题

总是追逐最新消息的智能体（或人）：

- 每当有新东西到达就半途放弃工作；
- 忘记落在后面的问题；
- 无法凭证据说明什么完成了、什么在等待、什么被阻塞；
- 为了知道进展到哪里而重读一切，烧掉配额和注意力。

## 一页纸的解决方案

每条工作通道都是一个炉灶。所有通道的纪律相同：

1. **到达即开票。** 每个任务、问题或链接在执行前都以 ID、时间、优先级和大小记录。记录只需几秒；执行等待轮次。
2. **每条通道炉灶上只有一个订单。** 先完成当前的——带证据交付，或声明阻塞并注明谁来解除——再取下一个。新消息只记录并批量确认，永不挤掉正在做的菜。
3. **通道内 FIFO。** 炉灶空出时，取最旧的就绪开放票。优先级（P0–P3）在开始前排定队列；同一级别内，到达顺序优先。
4. **唯一的打断：** 真正的 P0（有期限的健康/权利、今天会损失的钱、阻塞某个战线的损坏）、负责人明确的「先做这个」，或票上注明的等待第三方的阻塞。
5. **三次铃声：** 收到时，带 ID 和队列顺序确认；仅当任务大时在过半时，以可验证交付物衡量；结束时，带证据的结果。制作者不批准自己：大工作留在验证中。
6. **带证据关闭。** 没有票以光秃秃的「完成」关闭，也不会因年久而消失。

## 仓库地图

| 路径 | 它是什么 |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | 完整方法：优先级、大小、阻塞、铃声和例外 |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | 餐厅看板：工位、决策按钮和黄金规则（它展示，不指挥） |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | 如何与智能体连接：实时派发、归档/传承和同步的展示橱窗 |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | 检测到的改进、未链接的东西以及如何修复 |
| [`cola.py`](cola.py) | Markdown 中的确定性队列，无模型、无网络、无配额 |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | 可直接复制的示例队列 |
| [`tests/test_cola.py`](tests/test_cola.py) | 单炉灶和 FIFO 的测试 |

## 快速开始

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

队列住在一个人类和智能体都能读的 Markdown 文件里。脚本拒绝把第二个订单放到炉灶上：这种机械性的拒绝是方法的核心。

## 农场示例

Lucas 在门口喊出 59 项活。管事的不追逐最后一项：他把每项活连同编号记在册子上，每个工人完成手中的活，回来时取列表中最旧的一项。没有人没有记录的活，也没有半途的活因为来了更抢眼的一项而被放弃。

## 状态与维护

- 截至 2026-12-10 的状态：方法与多个智能体一起日常生产使用；带真实决策按钮的可视化看板；确定性队列已测试。
- 维护：每项规则变更当天记录在这里和本之家的脑中；开放的改进住在 [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) 中。
- 隐私：本仓库是通用的。秘密、客户数据、个人案例和凭据永不进入。

## 🔀 工作流程

用三张图讲述的厨房：方法的部件、订单从票到铃声的旅程，以及防止端上半成品菜的审查。

### 1. 架构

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

### 2. 工作流程 / 逐步使用

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. 验证与质量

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
## 支持这个项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的必要条件，不会购买功能或支持，也不会改变许可证。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请仅使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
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

## 许可证

MIT。见 [`LICENSE`](LICENSE)。

方法作者：**Lucas Mateo Tabares Franco**。

---

*结尾（2026-12-13 审查）：活跃并由本之家维护。使用方法：遵循「快速开始」；炉灶上只有一个订单，只凭可验证证据关闭。本 README 中没有密钥、令牌或私人数据；秘密存放在仓库之外的安全保管库中。作者：Lucas Mateo Tabares Franco。*
