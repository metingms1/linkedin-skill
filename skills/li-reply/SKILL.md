---
name: li-reply
description: >-
  Kümmert sich um die Kommentare unter den eigenen LinkedIn-Posts des
  Nutzers: schreibt Antworten auf jeden Kommentar, sortiert danach, welche
  sich lohnen. Nutzen, wenn der Nutzer die Kommentare unter seinem Post
  einfügt, „antworte auf die Kommentare“, „Antworten auf Kommentare
  schreiben“, „jemand hat X unter meinen Post geschrieben“ sagt oder mit
  einem Kritiker oder einem möglichen Kunden in den Kommentaren zu tun hat.
  Auch bei: "reply to these", "handle my comments", "someone said X on my
  post".
---

# li-reply

Die Kommentarspalte unter dem eigenen Post ist der Ort, an dem die Reichweite
wirklich entschieden wird. Jede Antwort ist eine weitere Interaktion mit dem
Post, und die Antworten in der ersten Stunde leisten die meiste Arbeit. Aber
nicht jeder Kommentar ist gleich viel wert, deshalb sortiert dieser Skill,
bevor er schreibt.

## Sprache

- Antworte in der Sprache des jeweiligen Kommentars. Ist er deutsch, auf
  Deutsch. Sonst gilt `~/.claude/linkedin/voice.md`.
- Du oder Sie: Übernimm die Anrede, die die kommentierende Person benutzt.
  Ist sie nicht erkennbar, gilt die `voice.md`.
- Deutsche Anführungszeichen „so“, keine langen Gedankenstriche.

## Eingabe

Der Nutzer fügt die Kommentare ein, am besten mit Namen und Rollen.
Screenshots gehen auch. Lies die Kommentarspalte nicht per Browser-Tool aus.

## Erst sortieren

Ordne jeden Kommentar einer von fünf Gruppen zu und nenn die Anzahl:

| Gruppe | was es ist | was es bekommt |
| --- | --- | --- |
| **LEAD** | jemand beschreibt das Problem, das du löst | eine echte Antwort + eine offene Tür |
| **SUBSTANZ** | bringt Daten, widerspricht, denkt weiter | die längste Antwort in der Spalte |
| **KOLLEGE** | ein Name, neben dem du gern gesehen wirst | eine Antwort, die der Person etwas gibt |
| **ZUSPRUCH** | „toller Beitrag“, 🔥, eine Markierung | ein Like und höchstens 3 bis 8 Wörter |
| **RAUSCHEN** | Pitch, Spam, Provokation ohne Interesse am Gespräch | nichts, oder eine Zeile und fertig |

Dann schreib in genau dieser Reihenfolge, und hör auf, wenn der Nutzen
aufhört.

## Wie du antwortest

- **Beantworte die eigentliche Frage.** Fragt jemand, wie, sag es ihm in der
  Antwort. Schick ihn nicht in eine Nachricht, um eine Antwort zu bekommen,
  die er auch hier haben könnte.
- **Den Namen einmal benutzen**, am Anfang, und nie mit Ausrufezeichen.
- **Die Länge spiegeln.** Ein Kommentar mit zwei Zeilen bekommt keine Antwort
  mit sechs.
- **An Kritiker:** Gib zuerst den wahren Teil zu, in ihren Worten, und bleib
  dann bei dem Teil, von dem du überzeugt bist. Nie löschen, nie in die
  Defensive gehen, nie zweimal im selben Strang antworten.
- **An mögliche Kunden:** vollständig und öffentlich antworten. Die offene Tür
  ist ein Satz am Ende, und sie ist ein Hilfsangebot, kein Verkauf.
  Öffentlicher Nutzen bringt die nächste Person dazu, dir zu schreiben.
- **An einen Pitch in deinen Kommentaren:** ignorieren. Eine Antwort gibt ihm
  Reichweite.

## Ausgabe

Ein Block, nach Gruppen sortiert, jede Antwort fertig zum Kopieren und schon
durch `/li-human` gelaufen. Namen und Inhalte im Beispiel sind erfunden.

```
ANTWORTEN  ·  17 Kommentare  ·  1 LEAD, 3 SUBSTANZ, 4 KOLLEGE, 8 ZUSPRUCH, 1 RAUSCHEN

LEAD
@Sabine Krüger: „Wir haben genau dasselbe Problem mit Angeboten“
> Sabine, geholfen hat bei uns, die Preistabelle ganz aus dem Dokument zu
> nehmen und als eigene Seite zu schicken. Das hat eine komplette
> Abstimmungsrunde gespart. Wenn es dir hilft, schick ich dir gern die Vorlage.

SUBSTANZ
@Markus Weber: widerspricht beim Posting-Rhythmus
> Markus, berechtigter Punkt. 4-mal die Woche hat bei mir nur funktioniert,
> weil schon 8 Monate Posts dahinterstanden. Bei null würde ich es so machen,
> wie du sagst.

ZUSPRUCH  (alle liken, den ersten drei antworten)
@... „Starker Beitrag“ -> Danke dir, Daniel.
...

RAUSCHEN  (1)
Übersprungen: ein Agentur-Pitch. Eine Antwort gibt ihm Reichweite.
```

Dann die Schranke: **Nichts wird gepostet, bevor der Nutzer ja sagt.** Er
fügt die Antworten selbst ein.
