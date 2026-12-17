<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="File restaurant de missions — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>Français</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Profil de Lucas Mateo Tabares Franco</a></p>

# File restaurant de missions

Méthode de travail pour les personnes et les agents qui reçoivent beaucoup d'ordres à la suite sans en perdre aucun ni abandonner à moitié celui déjà commencé.

## Architecture en un coup d'œil

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## Ce qu'elle inclut

| Règle | En pratique |
|---|---|
| Ticket d'abord | Capturer ID, heure, priorité et taille en secondes |
| Fourneau unique | Terminer ou déclarer un blocage avant de changer |
| FIFO | Dans chaque priorité, le plus vieux commande |
| Trois cloches | Réception, moitié si c'est grand, et clôture avec preuve |

## Le problème

Un agent (ou une personne) qui poursuit toujours le dernier message :

- abandonne le travail à moitié chaque fois que quelque chose de nouveau arrive ;
- oublie les questions restées derrière ;
- ne peut pas dire avec preuve ce qui a fini, ce qui attend et ce qui est bloqué ;
- brûle quota et attention à tout relire pour savoir où il en était.

## La solution en une page

Chaque voie de travail est un fourneau. La discipline est la même dans toutes :

1. **Ticket à l'arrivée.** Toute mission, question ou lien est capturé avec ID, heure, priorité et taille avant d'être exécuté. Capturer prend des secondes ; exécuter attend son tour.
2. **Une commande sur le fourneau par voie.** On termine l'actuelle —livraison avec preuve ou blocage déclaré avec qui débloque— avant de prendre la suivante. Un nouveau message capture et accuse par lot, ne déplace jamais le plat en cours.
3. **FIFO dans la voie.** Quand le fourneau se libère, on prend le ticket ouvert prêt le plus vieux. La priorité (P0–P3) ordonne la file avant de commencer ; dans le même niveau, l'arrivée commande.
4. **Seules interruptions :** vrai P0 (santé/droit avec échéance, argent perdu aujourd'hui, quelque chose de cassé qui bloque un front), « ceci d'abord » exprès de qui commande, ou blocage en attente d'un tiers noté dans le ticket.
5. **Trois cloches :** à la réception, accusé avec ID et ordre de file ; à moitié seulement si la mission est grande, mesurée contre des livrables vérifiables ; à la fin, résultat avec preuve. Qui produit ne s'approuve pas : le grand reste en vérification.
6. **Clôture avec preuve.** Aucun ticket ne se clôt avec un « prêt » sec ni ne disparaît par ancienneté.

## Carte du dépôt

| Chemin | Ce que c'est |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | La méthode complète : priorités, tailles, blocages, cloches et exceptions |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | Le tableau restaurant : stations, boutons de décision et règle d'or (il montre, il ne commande pas) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | Comment le connecter avec des agents : répartition vivante, archive/succession et vitrine synchronisée |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | Améliorations détectées, choses sans lien et comment elles se réparent |
| [`cola.py`](cola.py) | File déterministe en Markdown, sans modèle, sans réseau, sans quota |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | File d'exemple prête à copier |
| [`tests/test_cola.py`](tests/test_cola.py) | Tests du fourneau unique et du FIFO |

## Usage rapide

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

La file vit dans un fichier Markdown lisible par les humains et par les agents. Le script refuse de mettre une deuxième commande sur le fourneau : ce refus mécanique est le cœur de la méthode.

## Exemple de ferme

Lucas crie 59 tâches à la porte. Le contremaître ne court pas après la dernière : il note chaque tâche dans le livre avec son numéro, chaque ouvrier termine la tâche qu'il a en mains et, en revenant, prend la plus vieille de la liste. Personne ne reste sans tâche notée et aucune tâche à moitié n'est abandonnée parce qu'une plus voyante est arrivée.

## État et maintenance

- État au 2026-12-10 : méthode en production quotidienne avec plusieurs agents ; tableau visuel avec de vrais boutons de décision ; file déterministe testée.
- Maintenance : tout changement de règle se documente ici et dans le cerveau de la maison le même jour ; les améliorations ouvertes vivent dans [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md).
- Confidentialité : ce dépôt est générique. Secrets, données de clients, cas personnels et identifiants n'y entrent jamais.

## 🔀 Flux de travail

La cuisine racontée en trois diagrammes : les pièces de la méthode, le parcours d'une commande du ticket à la cloche, et la révision qui évite de servir un plat à moitié.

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

### 2. Flux de travail / usage pas à pas

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. Vérification et qualité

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
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas requis pour l'utiliser, n'achète ni fonctionnalités ni support, et ne change pas la licence.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; un envoi sur un autre réseau peut entraîner la perte des fonds.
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

## Licence

MIT. Voir [`LICENSE`](LICENSE).

Auteur de la méthode : **Lucas Mateo Tabares Franco**.

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Usage : suivre Usage rapide ; une commande sur le fourneau et clôture seulement avec preuve vérifiable. Aucune clé, aucun jeton ni donnée privée dans ce README ; les secrets vivent hors du dépôt, dans le coffre sécurisé. Auteur : Lucas Mateo Tabares Franco.*
