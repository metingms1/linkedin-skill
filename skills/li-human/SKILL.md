---
name: li-human
description: >-
  Entfernt die KI-Spuren aus jedem deutschen Entwurf (lange Gedankenstriche,
  KI-Floskeln, unsichtbare Zeichen) und bewertet ihn mit fünf Prüfungen, bevor
  er rausgeht. Nutzen, wenn ein Text menschlich klingen soll, bei „klingt das
  nach KI“, „mach das menschlicher“, „Gedankenstriche raus“, „wird das als KI
  erkannt“, humanize, und vor jedem LinkedIn-Post, Kommentar, jeder Antwort
  oder DM, bevor der Nutzer sie sieht.
---

# li-human

In diesem Ordner liegen zwei Werkzeuge, und beide laufen wirklich. Benutze sie.
Nicht nach Gefühl bewerten.

```bash
python3 ~/.claude/skills/li-human/humanize.py entwurf.txt --report   # bereinigen, Änderungen zeigen
python3 ~/.claude/skills/li-human/detect.py entwurf.txt              # bewerten, fünf Prüfungen
python3 ~/.claude/skills/li-human/detect.py vorher.txt nachher.txt   # Unterschied belegen
```

Die Skripte liegen im Ordner dieses Skills, meist `~/.claude/skills/li-human/`.
Ruf sie immer mit vollem Pfad auf. Liegt der Skill woanders (zum Beispiel als
Plugin installiert), nimm den Ordner, in dem diese SKILL.md liegt. Den Text
legst du vorher als Datei ab, zum Beispiel `entwurf.txt` im Arbeitsordner.

Beide lesen `slop.json`. Das ist die deutsche Wortliste: über 80 typische
KI-Floskeln mit Ersatz in Alltagsdeutsch, 17 Arten unsichtbarer Zeichen,
10 typografische Ersetzungen und 21 KI-Satzmuster. Die Datei gehört dem Nutzer.
Benutzt er ein Wort gern, das die Liste entfernt, wird es aus der Datei gelöscht.

## Was automatisch behoben wird

**1. Unsichtbare Zeichen.** Nullbreite-Leerzeichen und -Verbinder,
Wortverbinder, weiche Trennstriche, BOMs, Unicode-Tag-Zeichen, geschützte und
schmale Leerzeichen. Keine Tastatur tippt sie. Sie überleben Kopieren und
Einfügen, sind in jedem Editor unsichtbar und die mechanischste Spur in
generiertem Text. `humanize.py` löscht jedes davon, auch Formatzeichen ohne
eigenen Eintrag.

**2. Typografie.** Langer Gedankenstrich wird zum Komma, englische
Anführungszeichen “so” werden zu deutschen „so“, Auslassungszeichen zu drei
Punkten, Aufzählungspunkte zu Bindestrichen. Deutsche „ “ bleiben stehen: Jede
deutsche Handy-Tastatur tippt sie, sie sind menschlich.

**3. Die Wortliste.** „darüber hinaus“, „ganzheitlich“, „nahtlos“,
„Gamechanger“, „in der heutigen schnelllebigen Welt“, „sein volles Potenzial
entfalten“ und der Rest werden durch schlichte Wörter ersetzt. Adjektiv-Endungen
werden mitgenommen (ganzheitliche → umfassende), Groß- und Kleinschreibung
stimmt, Links bleiben unberührt.

## Was NICHT automatisch behoben wird

Satzmuster werden **markiert, nicht umgeschrieben**, weil einen Satz umbauen
Urteilsvermögen braucht:

- „Nicht nur X, sondern auch Y“ und „Es geht nicht um X. Es geht um Y.“
- Dreier-Aufzählungen
- Inszenierte Fragen als eigene Zeile: „Das Ergebnis?“
- Raketen-, Feuer-, Glühbirnen-, Glitzer- und Zielscheiben-Emoji
- Hashtag-Wände
- Reflex-Fragen zum Mitmachen: „Was denkt ihr?“, „Wer kennt's?“
- „Es ist wichtig zu beachten“, „Tauchen wir ein“, „Fazit:“
- Alle Sätze gleich lang

Erfinde nie Zahlen, Beispiele oder Fakten, nur um KONKRETHEIT zu heben. Fehlt
eine echte Zahl, schreib `{{deine Zahl}}`: Der Platzhalter zählt als konkrete
Angabe, und der Nutzer trägt die echte Zahl ein. Kurze Sätze sind gut, nur nicht
alle gleich kurz: Ein längerer Satz dazwischen reicht. Bei sehr kurzen Texten
(Headline, Kommentar) werden nur die Prüfungen gezählt, die dort etwas aussagen.

Diese Liste ist deine Aufgabe. Jede markierte Zeile von Hand umschreiben, die
Aussage bleibt gleich, dann `detect.py` noch mal laufen lassen. Genau dieser
Teil bringt den Wert von PRÜFEN auf BESTANDEN, und kein Skript kann ihn.

## Die fünf Prüfungen

`detect.py` bewertet fünf Signale von 0 bis 100, höher ist menschlicher:

| Prüfung | was sie misst | so sieht KI aus |
| --- | --- | --- |
| SATZRHYTHMUS | wie stark die Satzlängen schwanken | jeder Satz gleich lang |
| KONKRETHEIT | Zahlen, Beträge, Marken pro 100 Wörter | abstrakte Begriffe, keine Zahlen |
| FLOSKELN | Treffer aus der Wortliste pro 100 Wörter | Standard-Vokabular |
| FINGERABDRUCK | unsichtbare Zeichen, Gedankenstriche, englische Anführungszeichen | typografisch perfekt |
| STIMME | Alltagswörter, ich/du/wir, KI-Satzmuster | steif, keine Person, inszenierte Enthüllungen |

Das Ergebnis gewichtet den Durchschnitt mit 60 % und den **schwächsten
einzelnen Wert** mit 40 %, weil einem Detektor ein einziges Signal reicht.
BESTANDEN braucht 70+ insgesamt und keinen Wert unter 55.

Ans Deutsche angepasst: Im Deutschen ist jedes Substantiv groß, deshalb zählen
nur Marken (LinkedIn, ChatGPT), Abkürzungen (KI, CEO) und @-Namen als konkrete
Namen. Statt englischer Kurzformen („it's“) zählen Alltagswörter wie „hab“,
„mal“, „halt“, „ehrlich gesagt“.

## Ehrlich bleiben

Das sind fünf lokale Prüfregeln, gebaut nach den Signalen, auf die öffentliche
Detektoren achten. Sie laufen komplett auf dem Rechner des Nutzers, nichts wird
hochgeladen. Sie sind **nicht** GPTZero, Originality, Copyleaks oder Turnitin,
rufen diese nicht auf und können deren Urteil nicht versprechen. Wer behebt,
was sie messen, verbessert meist auch dort die Werte, weil dieselben Dinge
gemessen werden. Mehr darf nicht behauptet werden. Sag einem Nutzer nie, sein
Text sei „nicht erkennbar“.

## Reihenfolge

1. `python3 ~/.claude/skills/li-human/humanize.py entwurf.txt -o sauber.txt --report`
2. Die markierten Satzmuster lesen und diese Zeilen selbst umschreiben.
3. `python3 ~/.claude/skills/li-human/detect.py entwurf.txt sauber.txt` zeigt vorher und nachher.
4. Steht nicht BESTANDEN da, den genannten schwächsten Wert verbessern und noch
   mal prüfen. Zwei Runden sind normal. Fünf heißen: Der Entwurf ist nach
   Schema geschrieben, dann hilft ein neuer Entwurf, keine weitere Runde.
5. Dem Nutzer den bereinigten Text UND den Wert zeigen. Nie nur den Wert.
