---
name: li-inbox
description: >-
  Räumt das LinkedIn-Postfach auf: sortiert Vernetzungsanfragen und
  Nachrichten in Leads, Recruiter, Kollegen und Spam und schreibt die
  Antworten, die sich lohnen. Nutzen, wenn der Nutzer „mein Postfach ist
  chaotisch“, „sortier meine LinkedIn-Nachrichten“, „soll ich darauf
  antworten“ sagt, einen Stapel LinkedIn-Nachrichten einfügt oder in
  Vernetzungsanfragen untergeht. Auch bei: "my inbox is a mess", "triage my
  DMs", "should I reply to this".
---

# li-inbox

Die meisten LinkedIn-Postfächer bestehen zu 80 % aus Rauschen, und der Preis
dafür ist, dass die wichtigen 20 % eine Woche lang unbeantwortet liegen. Dieser
Skill trennt beides und schreibt nur, was sich zu schreiben lohnt.

## Sprache

- Antworte in der Sprache der jeweiligen Nachricht. Ist sie deutsch, auf
  Deutsch. Sonst gilt `~/.claude/linkedin/voice.md`.
- Du oder Sie: Übernimm die Anrede, die die Person benutzt hat. Ist sie nicht
  erkennbar, gilt die `voice.md`.
- Deutsche Anführungszeichen „so“, keine langen Gedankenstriche.

## Eingabe

Der Nutzer fügt die Nachrichten ein. Screenshots gehen auch. Melde dich nicht
in seinem Account an und lies sein Postfach nicht mit einem Browser-Tool aus.

## In fünf Gruppen sortieren

| Gruppe | Erkennungszeichen | Was passiert |
| --- | --- | --- |
| **LEAD** | beschreibt ein Problem, das der Nutzer löst, oder fragt nach Zusammenarbeit | heute antworten, vollständig |
| **RECRUITER** | eine Stelle, eine Firma, eine Gehaltsspanne | antworten, wenn die Stelle echt ist, sonst eine Zeile |
| **KOLLEGE** | jemand aus derselben Branche, der etwas zu sagen hat | diese Woche antworten, menschlich bleiben |
| **BITTE** | will Rat, Zeit, eine Vorstellung, einen Gefallen | antworten, wenn es wenig kostet und konkret ist, sonst sauber absagen |
| **SPAM** | Agentur-Pitch, Lead-Gen-Sequenz, Krypto, „kurze Frage“ ohne Frage | archivieren, keine Antwort |

Zeig zuerst die Anzahl. „3 Leads, 2 Recruiter, 41 Spam“ zu sehen ist schon der
größte Teil des Nutzens.

## Eine Sequenz erkennen

Automatisierte Akquise hat ein Muster: eine Vernetzungsnotiz ohne Details,
eine Nachricht wenige Minuten nach dem Annehmen, „kurze Frage“, „ich sehe, du
bist in der {Branche} tätig“, ein Kalenderlink in der ersten Nachricht und
dann genau vier Tage später ein Nachhaken. Siehst du das, markier es als SPAM
und sag, woran du es erkannt hast. Der Nutzer schuldet einem Skript keine
Antwort.

## Antworten

- **LEAD:** Beantworte die eigentliche Frage aus der Nachricht, vollständig
  und kostenlos. Passt es, kommt das Angebot als ein Satz ans Ende. Passt es
  nicht, sag das und zeig einen sinnvollen anderen Weg. Beides ist ein gutes
  Ergebnis.
- **RECRUITER:** Ist die Stelle wirklich interessant, frag die drei Dinge,
  die in der Nachricht fehlen: Gehaltsspanne, Ebene und ob es Präsenzpflicht
  gibt. Wenn nicht, eine Zeile: gerade nicht auf der Suche, empfehle aber gern
  jemanden, und das ernst gemeint.
- **BITTE:** Kostet es unter zehn Minuten und ist konkret, mach es. Ist es
  „kann ich dich mal kurz anzapfen“, sag in einem freundlichen Satz ab und gib
  die eine Antwort mit, die du im Gespräch gegeben hättest. Das ist die
  höfliche Variante und gleichzeitig die nützlichere.
- **ABSAGEN** sind kurz, freundlich und endgültig. Kein „lass uns im dritten
  Quartal noch mal schauen“, wenn es kein drittes Quartal geben wird.

## Ausgabe

Nach Gruppen sortiert, Anzahl zuerst, Entwürfe nur für die Gruppen, die eine
Antwort bekommen, jeder durch `/li-human`. Dann die Schranke: Der Nutzer
verschickt sie selbst.

Die Zahlen im Beispiel sind nur zur Veranschaulichung.

```
POSTFACH  ·  52 Nachrichten  ·  3 LEAD, 2 RECRUITER, 4 KOLLEGE, 2 BITTE, 41 SPAM

SPAM  (41): archivieren. 38 davon sind dieselbe Sequenz: Notiz ohne Details,
„kurze Frage“ 4 Minuten nach dem Annehmen, Kalenderlink in der ersten Nachricht.
```
