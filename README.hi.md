<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="रेस्तरां मिशन कतार — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml/badge.svg)](https://github.com/iglm/cola-restaurante-misiones/actions/workflows/tests.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/cola-restaurante-misiones) [![Last commit](https://img.shields.io/github/last-commit/iglm/cola-restaurante-misiones?style=flat-square&color=f59e0b)](https://github.com/iglm/cola-restaurante-misiones/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>हिन्दी</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco की प्रोफ़ाइल</a></p>

# रेस्तरां मिशन कतार

उन लोगों और एजेंटों के लिए कार्य विधि जो लगातार कई आदेश पाते हैं, बिना किसी को खोए और बिना पहले से शुरू किए हुए को आधे में छोड़े।

## एक नज़र में वास्तुकला

```mermaid
flowchart LR
  A["🎟️ Ticket al llegar"] --> B["📋 Cola por prioridad"]
  B --> C["🔥 Un pedido en el fogón"]
  C --> D["📄 Entrega con evidencia"]
  D --> E["🔔 Campanada de cierre"]
  C -->|bloqueo| F["⛔ Bloqueo declarado"]
```

## इसमें क्या शामिल है

| नियम | व्यवहार में |
|---|---|
| पहले टिकट | ID, समय, प्राथमिकता और आकार सेकंडों में दर्ज करना |
| एक ही चूल्हा | बदलने से पहले समाप्त करना या रुकावट घोषित करना |
| FIFO | हर प्राथमिकता के भीतर सबसे पुराना चलता है |
| तीन घंटियाँ | प्राप्ति, बड़ा हो तो मध्य, और साक्ष्य के साथ समापन |

## समस्या

एक एजेंट (या व्यक्ति) जो हमेशा नवीनतम संदेश के पीछे भागता है:

- हर बार कुछ नया आने पर काम आधे में छोड़ देता है;
- पीछे रह गए प्रश्न भूल जाता है;
- साक्ष्य के साथ नहीं कह सकता क्या समाप्त हुआ, क्या प्रतीक्षा कर रहा है और क्या रुका है;
- वह कहाँ था यह जानने के लिए सब फिर पढ़कर कोटा और ध्यान जलाता है।

## एक पृष्ठ पर समाधान

हर कार्य लेन एक चूल्हा है। अनुशासन सब में एक ही है:

1. **आगमन पर टिकट।** हर मिशन, प्रश्न या लिंक निष्पादन से पहले ID, समय, प्राथमिकता और आकार के साथ दर्ज होता है। दर्ज करने में सेकंड लगते हैं; निष्पादन अपनी बारी की प्रतीक्षा करता है।
2. **प्रति लेन चूल्हे पर एक आदेश।** वर्तमान को समाप्त किया जाता है —साक्ष्य के साथ वितरण या कौन खोलेगा सहित घोषित रुकावट— अगला लेने से पहले। नया संदेश दर्ज करता है और समूह में पुष्टि करता है, चल रहे व्यंजन को कभी नहीं हटाता।
3. **लेन के भीतर FIFO।** चूल्हा खाली होने पर सबसे पुराना तैयार खुला टिकट लिया जाता है। प्राथमिकता (P0–P3) शुरू करने से पहले कतार को क्रम देती है; उसी स्तर के भीतर आगमन चलता है।
4. **एकमात्र रुकावटें:** असली P0 (समय-सीमा वाला स्वास्थ्य/अधिकार, आज खोने वाला पैसा, किसी मोर्चे को रोकने वाली टूटी चीज़), आदेश देने वाले का स्पष्ट «पहले यह», या टिकट में दर्ज किसी तीसरे पक्ष की प्रतीक्षा में रुकावट।
5. **तीन घंटियाँ:** प्राप्ति पर ID और कतार क्रम के साथ पुष्टि; मध्य में केवल यदि मिशन बड़ा हो, सत्यापन योग्य वितरणों के विरुद्ध मापा गया; अंत में साक्ष्य के साथ परिणाम। जो बनाता है वह खुद को स्वीकृत नहीं करता: बड़ा सत्यापन में रहता है।
6. **साक्ष्य के साथ समापन।** कोई टिकट केवल «हो गया» से बंद नहीं होता और न ही पुरानेपन से गायब होता है।

## रिपॉज़िटरी मानचित्र

| पथ | यह क्या है |
|---|---|
| [`docs/metodo.md`](docs/metodo.md) | पूर्ण विधि: प्राथमिकताएँ, आकार, रुकावटें, घंटियाँ और अपवाद |
| [`docs/tablero-visual.md`](docs/tablero-visual.md) | रेस्तरां बोर्ड: स्टेशन, निर्णय बटन और स्वर्ण नियम (दिखाता है, आदेश नहीं देता) |
| [`docs/integracion-agentes.md`](docs/integracion-agentes.md) | एजेंटों से कैसे जोड़ें: जीवंत वितरण, संग्रह/उत्तराधिकार और सिंक की गई प्रदर्शन खिड़की |
| [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) | पाए गए सुधार, बिना लिंक की चीज़ें और वे कैसे ठीक होती हैं |
| [`cola.py`](cola.py) | Markdown में निर्धारक कतार, बिना मॉडल, बिना नेटवर्क, बिना कोटा |
| [`examples/cola-ejemplo.md`](examples/cola-ejemplo.md) | नकल के लिए तैयार उदाहरण कतार |
| [`tests/test_cola.py`](tests/test_cola.py) | एकल चूल्हे और FIFO के परीक्षण |

## त्वरित उपयोग

```bash
python3 cola.py --file mi-cola.md add P1 "Revisar el informe de cosecha"
python3 cola.py --file mi-cola.md list
python3 cola.py --file mi-cola.md next
python3 cola.py --file mi-cola.md start Q-01
python3 cola.py --file mi-cola.md close Q-01 "informe verificado en destino"
python3 -m unittest discover -s tests -v
```

कतार एक Markdown फ़ाइल में रहती है जिसे मनुष्य और एजेंट पढ़ सकते हैं। स्क्रिप्ट दूसरा आदेश चूल्हे पर रखने से इनकार करती है: वह यांत्रिक इनकार विधि का हृदय है।

## खेत का उदाहरण

Lucas दरवाज़े पर 59 काम चिल्लाता है। प्रबंधक अंतिम के पीछे नहीं भागता: वह हर काम को उसके नंबर के साथ पुस्तक में लिखता है, हर मज़दूर अपने हाथों का काम समाप्त करता है और लौटने पर सूची का सबसे पुराना लेता है। कोई दर्ज काम के बिना नहीं रहता और कोई आधा काम इसलिए नहीं छोड़ा जाता कि अधिक आकर्षक आ गया।

## स्थिति और रखरखाव

- 2026-12-10 तक स्थिति: कई एजेंटों के साथ दैनिक उत्पादन में विधि; असली निर्णय बटनों वाला दृश्य बोर्ड; निर्धारक कतार परखी हुई।
- रखरखाव: नियम का हर बदलाव उसी दिन यहाँ और घर के मस्तिष्क में दर्ज होता है; खुले सुधार [`docs/mejoras-y-enlaces.md`](docs/mejoras-y-enlaces.md) में रहते हैं।
- गोपनीयता: यह रिपॉज़िटरी सामान्य है। रहस्य, ग्राहक डेटा, व्यक्तिगत मामले और क्रेडेंशियल कभी प्रवेश नहीं करते।

## 🔀 कार्यप्रवाह

तीन आरेखों में कही गई रसोई: विधि के भाग, टिकट से घंटी तक आदेश की यात्रा, और वह समीक्षा जो आधा व्यंजन परोसने से रोकती है।

### 1. वास्तुकला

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

### 2. कार्यप्रवाह / चरण-दर-चरण उपयोग

```mermaid
flowchart LR
  A["1. add: anotar el ticket al llegar"] --> B["2. list: ver la cola completa"]
  B --> C["3. next: tomar el más viejo de su prioridad"]
  C --> D["4. start: un solo pedido en el fogón"]
  D --> E["5. Trabajar hasta entregar o declarar bloqueo"]
  E --> F["6. close: cerrar con la evidencia en destino"]
```

### 3. सत्यापन और गुणवत्ता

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
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुफ़्त और ओपन सोर्स है, और ऐसी ही रहेगी। यदि यह आपको उपयोगी लगे और आप Lucas Mateo Tabares Franco के काम का समर्थन करना चाहें, तो आप स्वैच्छिक दान कर सकते हैं। दान करना इसके उपयोग की शर्त नहीं है, इससे सुविधाएँ या सहायता नहीं मिलती, और लाइसेंस नहीं बदलता।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क; न्यूनतम जमा >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

प्रत्येक संपत्ति के लिए दिखाए गए नेटवर्क का ही उपयोग करें; किसी अन्य नेटवर्क से भेजने पर धन खो सकता है।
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

## लाइसेंस

MIT। [`LICENSE`](LICENSE) देखें।

विधि के लेखक: **Lucas Mateo Tabares Franco**।

---

*समापन (समीक्षा 2026-12-13): सक्रिय है और घर द्वारा बनाए रखा जाता है। उपयोग: त्वरित उपयोग का पालन करें; चूल्हे पर एक आदेश और समापन केवल सत्यापन योग्य साक्ष्य के साथ। इस README में कोई कुंजी, टोकन या निजी डेटा नहीं है; रहस्य रिपॉज़िटरी के बाहर, सुरक्षित तिजोरी में रहते हैं। लेखक: Lucas Mateo Tabares Franco।*
