<div align="center">

# 🚪 THREE DOORS

**Three doors. Four rounds. One chance to survive.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-zero-22C55E)
![Game](https://img.shields.io/badge/game-terminal-8B5CF6)

Een klein Python-spel waarin je elke ronde een deur kiest. Haal jij de vierde ronde?

</div>

---

## 🎮 Zo werkt het

Kies deur **1**, **2** of **3**. Elke keuze heeft **33% kans op verlies**. Overleef vier rondes om te winnen. De deuren hebben dezelfde kans: je keuze verandert de moeilijkheid niet.

- Ongeldige invoer kost geen ronde.
- Met **Q** stop je het spel.
- Na winst of verlies opent na drie seconden een YouTube-video in je browser.
- Kleuren verschijnen automatisch in terminals die ANSI-kleuren ondersteunen; bij omgeleide uitvoer blijft de tekst zonder kleurcodes.

```text
  THREE DOORS
  Choose a door. Survive four rounds.

  ROUND 1 / 4
  +-------+   +-------+   +-------+
  |       |   |       |   |       |
  |   1   |   |   2   |   |   3   |
  |     o |   |     o |   |     o |
  +-------+   +-------+   +-------+

  Choose [1 / 2 / 3 / Q]: 2
  You survived!
```

## 🚀 Starten

Installeer Python 3.10 of nieuwer, open deze projectmap in je terminal en voer uit:

```bash
python3 game.py
```

Op Windows kun je ook `py game.py` gebruiken. Je hoeft geen extra pakketten te installeren.

Liever spelen zonder dat de browser opent?

```bash
python3 game.py --no-video
```

Met `--no-delay` sla je alleen de wachttijd voor de video over.

## 🧠 Wat zit erin?

| Onderdeel | Gebruik |
| :--- | :--- |
| `random` | Bepaalt per geldige keuze of je overleeft |
| `for` en `while` | Spelrondes en invoercontrole |
| `if` | Verlies, winst en stoppen afhandelen |
| Functies | Layout, spel en starten apart houden |
| `webbrowser` | Opent de video die bij de uitkomst hoort |
| `argparse` | Opties voor video's en wachttijd |

De kans om alle vier rondes te overleven is ongeveer **20,15%** (`0.67 ** 4`).

## ✅ Controleren

```bash
python3 -m unittest discover -s tests -v
```

De tests controleren onder andere verlies in de laatste ronde, winst, ongeldige invoer en stoppen. Tijdens deze tests openen geen video's.

## 📁 Bestanden

```text
three-doors/
├── game.py            # Het spel
├── tests/
│   └── test_game.py   # Controles van de spelregels
└── README.md          # Uitleg en starten
```
