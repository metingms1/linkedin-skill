---
name: li-carousel
description: >-
  Baut einen LinkedIn-Dokument-Post (Karussell): Text für jede Folie, das
  Cover, für das sich das Wischen lohnt, und das PDF zum Hochladen. Nutzen,
  wenn der Nutzer „Karussell“, „LinkedIn-Karussell“, „Dokument-Post“, „Folien
  für LinkedIn“, „PDF-Post“, „mach daraus ein Karussell“ sagt oder eine Idee
  in Listenform hat, die als Textpost untergehen würde. Auch bei: "carousel",
  "document post", "slides for LinkedIn", "turn this into a carousel".
---

# li-carousel

Dokument-Posts haben die höchste Verweildauer auf LinkedIn, weil ein Wischen
zählt und ein Scrollen nicht. Das Format belohnt einen Gedanken, der in
Schritte zerlegt ist. Es bestraft einen Textpost, der in Stücke geschnitten
wurde.

## Sprache

- Schreib Folien und Post-Text auf Deutsch, außer in
  `~/.claude/linkedin/voice.md` steht eine andere Sprache. Du oder Sie
  ebenfalls aus der `voice.md`.
- Deutsche Anführungszeichen „so“, Zahlen im deutschen Format, keine langen
  Gedankenstriche. Deutsche Wörter sind länger als englische: Halt die
  Wortgrenzen pro Folie trotzdem ein und kürz lieber, als die Schrift zu
  verkleinern.

## Wann statt eines Textposts

Nimm ein Karussell, wenn die Idee eine **Abfolge** hat: Schritte, einen
Countdown, eine Entwicklung von Vorher zu Nachher, ein Modell mit mehreren
Teilen. Nimm einen Textpost, wenn die Idee eine einzige Aussage ist. Eine
Aussage auf acht Folien zu verteilen ist der häufigste Grund, warum Karussells
scheitern. Wenn der Nutzer genau das hat, sag es ihm und schick ihn zu
`/li-post`.

## Aufbau

8 bis 12 Folien. Unter 8 ist es ein Textpost. Über 12 bricht die Quote derer,
die bis zum Ende wischen, steil ein.

```
1        COVER      der Hook, höchstens 6 Wörter, plus eine Zeile Versprechen
2        EINSATZ    warum das wichtig ist, in einem Satz
3-N      EIN GEDANKE PRO FOLIE. Eine Überschrift mit 3 bis 7 Wörtern und
                    darunter höchstens 25 Wörter. Braucht eine Folie einen
                    Absatz, sind es zwei Folien.
N+1      ZUSAMMENFASSUNG  alles als Liste, damit der Screenshot nützlich ist
LETZTE   AUFRUF     eine Handlung. Folgen, ein Stichwort kommentieren oder der Link. Eine.
```

## Regeln für den Folientext

- **Folie 1 macht 80 % des Ergebnisses.** Sechs Wörter. Groß. Der Rest des
  Karussells kann ein Cover nicht retten, bei dem niemand wischt.
- **Jede Folie nummerieren** (3/10). Wer das Ende sieht, wischt eher bis
  dorthin.
- **Keine Folie ist ein Absatz.** Passt es nicht in 25 Wörter, teil es auf.
- **Die Zusammenfassung ist die Folie, von der Leute einen Screenshot
  machen.** Sie muss für sich allein stehen.
- **Der Name oder Handle des Nutzers auf jeder Folie**, klein, unten in der
  Ecke. Screenshots reisen ohne dich weiter.

## Das PDF bauen

LinkedIn will ein PDF, 1080x1350 (4:5) für die größte Fläche im Feed, unter
100 MB, unter 300 Seiten. Bau es als HTML und druck es als PDF:

```bash
# eine Seite pro Folie, 1080x1350, keine Ränder
# dann: Chrome headless --print-to-pdf oder ein anderes HTML-zu-PDF-Werkzeug, das du schon nutzt
```

Schreib das HTML mit einer `<section>` pro Folie, `width:1080px; height:1350px;
page-break-after:always`, einer einzigen Akzentfarbe und Schrift nicht
kleiner als 28px, weil die Leute das am Handy in Vorschaugröße lesen. Gibt es
in diesem Projekt einen Marken-Skill oder ein Designsystem, nutz es und erfinde
keine eigene Farbpalette.

## Ausgabe

Zuerst der Text Folie für Folie, als nummerierte Liste, die der Nutzer in zehn
Sekunden lesen kann. Dann der **Post-Text** dazu: Auch ein Karussell braucht
2 bis 3 Zeilen darüber, und die sind der eigentliche Hook im Feed. Schick
beides durch `/li-human`. Das PDF baust du erst, wenn der Nutzer den Text
freigegeben hat.

Nichts wird auf LinkedIn hochgeladen. Der Nutzer postet das PDF selbst.
