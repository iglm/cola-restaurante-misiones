<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="Fila restaurante de missões — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Português</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Perfil de Lucas Mateo Tabares Franco</a></p>

# Fila restaurante de missões

Método de trabalho para pessoas e agentes que recebem muitas ordens seguidas sem perder nenhuma nem abandonar pela metade a que já começaram.

## Arquitetura numa olhada

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## O que inclui

| Regra | Na prática |
|---|---|
| Ticket primeiro | Capturar ID, hora, prioridade e tamanho em segundos |
| Fogão único | Terminar ou declarar bloqueio antes de mudar |
| FIFO | Dentro de cada prioridade manda o mais velho |
| Três sinos | Recebimento, metade se for grande e fechamento com evidência |

## O problema

Um agente (ou uma pessoa) que persegue sempre a última mensagem:

- abandona trabalho pela metade cada vez que chega algo novo;
- esquece perguntas que ficaram para trás;
- não pode dizer com evidência o que terminou, o que espera e o que está bloqueado;
- queima cota e atenção relendo tudo para saber onde ia.

## A solução numa página

Cada faixa de trabalho é um fogão. A disciplina é a mesma em todas:

1. **Ticket ao chegar.** Toda missão, pergunta ou link captura-se com ID, hora, prioridade e tamanho antes de executar-se. Capturar toma segundos; executar espera sua vez.
2. **Um pedido no fogão por faixa.** Termina-se o atual —entrega com evidência ou bloqueio declarado com quem desbloqueia— antes de tomar o seguinte. Uma mensagem nova captura e acusa em lote, nunca desloca o prato em curso.
3. **FIFO dentro da faixa.** Ao liberar o fogão toma-se o ticket aberto mais velho pronto. A prioridade (P0–P3) ordena a fila antes de começar; dentro do mesmo nível manda a chegada.
4. **Únicas interrupções:** P0 verdadeiro (saúde/direito com vencimento, dinheiro que se perde hoje, algo quebrado que bloqueia uma frente), «isto primeiro» expresso de quem manda, ou bloqueio esperando um terceiro anotado no ticket.
5. **Três sinos:** ao receber, acuse com ID e ordem de fila; na metade só se a missão for grande, medida contra entregáveis verificáveis; ao acabar, resultado com evidência. Quem produz não se aprova: o grande fica em verificação.
6. **Fechamento com evidência.** Nenhum ticket fecha com «pronto» seco nem desaparece por antiguidade.

## Mapa do repositório

| Rota | O que é |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | O método completo: prioridades, tamanhos, bloqueios, sinos e exceções |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | O tabuleiro restaurante: estações, botões de decisão e regra de ouro (mostra, não manda) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | Como conectá-lo com agentes: despacho vivo, arquivo/sucessão e vitrine sincronizada |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | Melhorias detectadas, coisas sem ligar e como se reparam |
| [`cola.py`](cola.py) | Fila determinista em Markdown, sem modelo, sem rede, sem cota |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | Fila de exemplo pronta para copiar |
| [`tests/test_cola.py`](tests/test_cola.py) | Testes do fogão único e do FIFO |

## Uso rápido

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

A fila vive num arquivo Markdown legível por humanos e por agentes. O script recusa meter um segundo pedido no fogão: essa negativa mecânica é o coração do método.

## Exemplo de fazenda

Lucas grita 59 tarefas na porta. O capataz não corre atrás da última: anota cada tarefa no livro com seu número, cada peão termina a tarefa que tem nas mãos e ao voltar toma a mais velha da lista. Ninguém fica sem tarefa anotada e nenhuma tarefa pela metade abandona-se porque chegou outra mais chamativa.

## Estado e manutenção

- Estado em 2026-12-10: método em produção diária com vários agentes; tabuleiro visual com botões reais de decisão; fila determinista testada.
- Manutenção: toda mudança de regra documenta-se aqui e no cérebro da casa no mesmo dia; as melhorias abertas vivem em [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md).
- Privacidade: este repositório é genérico. Nunca entram segredos, dados de clientes, casos pessoais nem credenciais.

## 🔀 Fluxos de trabalho

A cozinha contada em três diagramas: as peças do método, o percurso de um pedido desde o ticket até o sino, e a revisão que evita servir um prato pela metade.

### 1. Arquitetura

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

### 2. Fluxo de trabalho / uso passo a passo

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. Verificação e qualidade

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
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e continuará sendo. Se ele for útil para você e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra recursos nem suporte, e não muda a licença.

- **Binance Pay ID (UID da Binance):** `73300140`

<details>
<summary>Doação com criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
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

## Licença

MIT. Ver [`LICENSE`](LICENSE).

Autor do método: **Lucas Mateo Tabares Franco**.

---

*Fechamento (revisão 2026-12-13): ativo e em manutenção pela casa. Uso: seguir Uso rápido; um pedido no fogão e fechamento só com evidência verificável. Sem chaves, tokens nem dados privados neste README; os segredos vivem fora do repositório, no cofre seguro. Autor: Lucas Mateo Tabares Franco.*
