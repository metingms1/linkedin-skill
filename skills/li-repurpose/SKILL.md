---
name: li-repurpose
description: >-
  Macht aus einem langen Inhalt (YouTube-Video, Podcast, Newsletter,
  Blogartikel, Transkript oder Kundengespräch) eine Woche LinkedIn-Posts.
  Nutzen, wenn der Nutzer „mach daraus LinkedIn-Posts“, „Inhalt
  wiederverwerten“, „aus meinem Video/Newsletter/Podcast Posts machen“, „ich
  hab ein Transkript“ sagt oder einen langen Text einfügt und ihn auf
  LinkedIn bringen will. Auch bei: "repurpose this", "turn this into posts",
  "I have a video/newsletter/transcript".
---

# li-repurpose

Ein guter langer Inhalt steckt voller Posts, meist vier bis sechs. Die meisten
holen einen raus und werfen den Rest weg.

## Sprache

- Schreib die Posts auf Deutsch, auch wenn die Quelle englisch ist, außer in
  `~/.claude/linkedin/voice.md` steht eine andere Sprache. Du oder Sie
  ebenfalls aus der `voice.md`.
- Zitate aus einer fremdsprachigen Quelle sinngemäß übersetzen und nicht als
  wörtliches Zitat ausgeben.
- Deutsche Anführungszeichen „so“, Zahlen im deutschen Format, keine langen
  Gedankenstriche.

## Eingabe

Ein Transkript, ein Artikel, ein Newsletter, ein Skript, eine
Gesprächszusammenfassung. Gibt der Nutzer eine YouTube-URL und es steht in der
Sitzung ein Transkript-Tool bereit, nutz es. Sonst bitte ihn, den Text
einzufügen. Lies alles, bevor du irgendetwas herausziehst.

## Herausziehen, nicht zusammenfassen

Eine Zusammenfassung eines Videos ist kein Post. Niemand will die
Zusammenfassung. Geh den Inhalt durch und zieh die Stellen heraus, die für sich
allein stehen:

| Fundstück | was es ist |
| --- | --- |
| **Thesen** | jeder Satz, der eine Diskussion auslösen würde |
| **Zahlen** | jede Zahl, jeder Betrag, jede Dauer, jeder Prozentwert |
| **Geschichten** | jeder Moment mit einer Person, einer Szene und einem Preis |
| **Mechanismen** | jede Erklärung nach dem Muster „das funktioniert so: ...“ |
| **Fehler** | jedes Eingeständnis, dass etwas schiefging |
| **Sätze** | jeder Satz, der schon so, wie er ist, zitierfähig ist |

Liste auf, was du gefunden hast, mit Anzahl, bevor du irgendetwas schreibst.
Ergibt der Inhalt weniger als vier Fundstücke, ist er dünn, und vier Posts,
die man aus ihm herauspresst, werden auch dünn. Sag das.

## Dann die Woche bauen

Aus jedem Fundstück wird ein Post, und jeder Post muss komplett für sich
stehen: Der Leser hat das Video nicht gesehen und wird es nie sehen. Schreib
nie „wie ich in meinem letzten Video gesagt habe“. Der Post ist die Sache
selbst.

Gib jedem Post eine Hook-Formel aus `li-post/hooks.json` und wechsle sie ab:
Fünf Posts aus einer Quelle mit derselben Hook-Form wirken wie eine
Content-Fabrik.

Verteil sie so über die Woche, dass die stärkste These zuerst kommt, die
Geschichte in der Wochenmitte und der Mechanismus-Post zuletzt, wenn die
Leute, denen die ersten gefallen haben, schon darauf warten.

## Ausgabe

Quelle und Zahlen im Beispiel sind erfunden.

```
QUELLE: „Warum wir kostenlose Erstgespräche abgeschafft haben“ (18 Min., 3.400 Wörter)

GEFUNDEN  4 Thesen, 6 Zahlen, 2 Geschichten, 3 Mechanismen, 1 Fehler, 5 zitierfähige Sätze

WOCHE
DI  #1  Gegenthese       Erstgespräche sind eine Steuer, die du für eine schlechte Webseite zahlst
MI  #17 Zeitanker        6 Stunden pro Woche zurück, weil wir einen Kalenderlink gelöscht haben
DO  #9  Story-Kaltstart  „Können wir nicht kurz telefonieren?“
FR  #21 Direkter Nutzen  Das Formular mit 4 Fragen, das das Gespräch ersetzt hat. Kopier es dir.

Sag „schreib Dienstag“, dann schreibe ich den Post.
```

Dann schreibst du auf Wunsch einen nach dem anderen, jeden über `/li-post` und
`/li-human`. Kipp nicht vier fertige Posts auf einmal aus: Sie klingen dann
alle gleich, und der Nutzer überarbeitet keinen davon.
