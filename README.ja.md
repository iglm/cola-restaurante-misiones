<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="レストラン式ミッションキュー — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>日本語</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco のプロフィール</a></p>

# レストラン式ミッションキュー

多くの命令を続けて受け取る人とエージェントのための作業方法。どれも失わず、すでに始めたものを途中で放棄しません。

## 一目で見るアーキテクチャ

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## 含まれるもの

| ルール | 実践では |
|---|---|
| まずチケット | ID、時刻、優先度、大きさを数秒で記録 |
| 炉は 1 つ | 切り替える前に終えるか、ブロックを宣言 |
| FIFO | 各優先度の中では最も古いものが優先 |
| 3 つのベル | 受領、大きければ中間、証拠付きの終了 |

## 問題

常に最新のメッセージを追いかけるエージェント（または人）は：

- 新しいものが来るたびに仕事を途中で放棄します；
- 後ろに残った質問を忘れます；
- 何が終わり、何が待ち、何がブロックされているかを証拠付きで言えません；
- どこまで進んだか知るためにすべてを読み直して、クォータと注意を燃やします。

## 1 ページの解決策

各作業レーンは炉です。規律はすべて同じです：

1. **到着時にチケット。** すべてのミッション、質問、リンクは、実行前に ID、時刻、優先度、大きさで記録されます。記録は数秒。実行は順番を待ちます。
2. **レーンごとに炉の上の注文は 1 つ。** 現在のものを終えてから——証拠付きの納品、または誰が解除するかを伴うブロック宣言——次を取ります。新しいメッセージは記録してまとめて確認し、進行中の皿を決して押しのけません。
3. **レーン内 FIFO。** 炉が空いたら、準備できた最も古いオープンチケットを取ります。優先度（P0–P3）が開始前に列を整え、同じレベル内では到着順が優先します。
4. **唯一の中断：** 本物の P0（期限のある健康／権利、今日失われるお金、戦線をブロックする壊れたもの）、指揮者からの明示的な「まずこれ」、またはチケットに記された第三者待ちのブロック。
5. **3 つのベル：** 受領時に ID とキューの順序で確認。ミッションが大きい場合のみ中間で、検証可能な成果物に対して測定。終了時に証拠付きの結果。制作者は自分を承認しません。大きなものは検証に残ります。
6. **証拠付きの終了。** どのチケットも素っ気ない「完了」で閉じず、古さで消えもしません。

## リポジトリの地図

| パス | それは何か |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | 完全な方法：優先度、大きさ、ブロック、ベル、例外 |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | レストランボード：ステーション、決定ボタン、黄金律（示すもので、命令しない） |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | エージェントとの接続方法：生きた配分、アーカイブ／継承、同期したショーケース |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | 検出された改善、リンクされていないもの、その修理方法 |
| [`cola.py`](cola.py) | Markdown の決定論的キュー。モデルなし、ネットワークなし、クォータなし |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | コピーできる例のキュー |
| [`tests/test_cola.py`](tests/test_cola.py) | 単一の炉と FIFO のテスト |

## クイックスタート

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

キューは人間とエージェントが読める Markdown ファイルに住みます。スクリプトは 2 つ目の注文を炉に置くことを拒否します。その機械的な拒否が方法の心臓です。

## 農場の例

Lucas がドアで 59 の仕事を叫びます。管理人は最後のものを追いかけません。各仕事を番号とともに帳簿に記し、各作業者は手にある仕事を終え、戻ったらリストの最も古いものを取ります。記録された仕事のない人はおらず、目立つものが来たからといって途中の仕事が放棄されることもありません。

## 状態と保守

- 2026-12-10 時点の状態：複数のエージェントと日常的に本番使用中。実際の決定ボタン付きのビジュアルボード。決定論的キューはテスト済み。
- 保守：ルールの変更はすべて同日にここに家の脳に記録されます。開いている改善は [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) に住みます。
- プライバシー：このリポジトリは汎用です。秘密、顧客データ、個人的なケース、認証情報は決して入りません。

## 🔀 ワークフロー

3 つの図で語る厨房：方法の部品、チケットからベルまでの注文の旅、そして半分できた皿を出すのを防ぐレビュー。

### 1. アーキテクチャ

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

### 2. ワークフロー／段階的な使用

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. 検証と品質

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
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意で寄付できます。寄付は使用の要件ではなく、機能やサポートを購入するものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>暗号資産による寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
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

## ライセンス

MIT。[`LICENSE`](LICENSE) を参照。

方法の著者：**Lucas Mateo Tabares Franco**。

---

*締め（2026-12-13 レビュー）：アクティブで、家が保守しています。使い方：クイックスタートに従うこと。炉の上の注文は 1 つ、終了は検証可能な証拠がある場合のみ。この README にキー、トークン、私的データはありません。秘密はリポジトリの外、安全な保管庫にあります。著者：Lucas Mateo Tabares Franco。*
