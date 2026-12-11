# 🚪 THREE DOORS/Rage Room

**Three doors. One hundred rounds. Extra lives.**

[🎮 Speel direct in je browser](https://arianskb.github.io/three-doors/)

## Spelregels

Kies deur **1**, **2** of **3**. Elke geldige keuze heeft **33% kans op verlies**. Haal alle **100 rondes** om te winnen.

- Je begint met **0 extra levens**.
- Na elke **5 overleefde rondes** krijg je één extra leven. Je ziet een melding als je er een verdient.
- Bij een foute keuze gebruik je automatisch één extra leven en ga je naar de volgende ronde. Je ziet hoeveel levens overblijven.
- Een ronde waarin je een leven gebruikt telt niet mee als overleefde ronde voor het verdienen van levens.
- Verlies je zonder extra levens? Dan is het game over.
- Na winst of definitief verlies opent na **3 seconden** de bijbehorende YouTube-video.

## Webversie

Speel op **[arianskb.github.io/three-doors](https://arianskb.github.io/three-doors/)**, of open `index.html` lokaal. Klik op een deur of gebruik de toetsen **1**, **2** en **3**. Er is een teller voor je extra levens. Je hoeft niets te installeren.

## Python-versie

De Python-versie staat in `game.py` en gebruikt dezelfde spelregels. Start vanuit de projectmap:

```bash
python3 game.py
```

Op Windows kun je `py game.py` gebruiken. De code gebruikt alleen ingebouwde Python-modules. Ongeldige invoer kost geen ronde.

## Controles

```bash
python3 -m unittest discover -s tests -v
```

De controles testen onder andere winst na 100 rondes, het verdienen en gebruiken van levens, ongeldige invoer en verlies zonder levens. Tijdens de tests worden video’s en wachttijden overgeslagen.
