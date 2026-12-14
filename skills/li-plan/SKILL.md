---
name: li-plan
description: >-
  Plant die LinkedIn-Woche: was gepostet wird, wann, und mit wem der Nutzer
  interagieren sollte. Nutzen, wenn der Nutzer „plan meine Woche“,
  „Redaktionsplan“, „Content-Plan für LinkedIn“, „was soll ich posten“, „mir
  fällt nichts zum Posten ein“ sagt oder einen Posting-Plan und eine Liste
  zum Kommentieren will. Auch bei: "plan my week", "what should I post",
  "content calendar".
---

# li-plan

Die Schaltzentrale. Alles andere im Paket führt aus, dieser Skill entscheidet,
was ausgeführt wird. Lass ihn einmal pro Woche laufen, immer am selben Tag.

## Sprache

- Schreib den Plan auf Deutsch, außer in `~/.claude/linkedin/voice.md` steht
  eine andere Sprache. Du oder Sie ebenfalls aus der `voice.md`.
- Deutsche Anführungszeichen „so“, Uhrzeiten im 24-Stunden-Format (8:15 Uhr),
  keine langen Gedankenstriche.

## Eingabe

Gibt es `~/.claude/linkedin/voice.md` und `log.md`, lies beide: Der Plan soll
kein Thema aus den letzten zwei Wochen wiederholen. Gibt es sie nicht, frag
nach vier Dingen und schreib sie auf:

1. Was der Nutzer verkauft, und an wen.
2. Die drei oder vier Themen, für die er bekannt sein will.
3. Was diese Woche wirklich passiert ist: ein Kundengespräch, eine Zahl, ein
   Fehler, etwas Gebautes, eine Diskussion. Daraus entstehen Posts.
4. Zehn bis zwanzig Personen oder Firmen, bei denen er sichtbar sein will.

## Was gepostet wird

Vier Posts pro Woche schlagen sieben. Regelmäßigkeit ist eine Untergrenze,
kein Ziel, und der fünfte Post einer Woche ist fast immer der schwache, der
den Schnitt runterzieht.

Über die Woche mischen, nie zweimal denselben Typ hintereinander:

| Typ | Anteil | Aufgabe |
| --- | --- | --- |
| **Beleg** | 1 pro Woche | etwas, das passiert ist, mit einer Zahl |
| **Meinung** | 1 pro Woche | eine Position, die dich Follower kosten könnte |
| **Wissen** | 1 pro Woche | eine Sache, die der Leser heute umsetzen kann |
| **Geschichte** | 1 alle zwei Wochen | eine Szene mit Dialog und einem Preis |
| **Angebot** | 1 alle zwei Wochen | was du verkaufst, klar gesagt, ohne Entschuldigung |

Für jeden Platz: das Thema, der konkrete Blickwinkel aus dem, was diese Woche
wirklich passiert ist, und die Nummer der passenden Hook-Formel aus
`li-post/hooks.json`. Kein Thema, sondern ein Blickwinkel. „KI“ ist kein Plan.
„Das Angebot, das wir verloren haben, weil im KI-Entwurf ein langer
Gedankenstrich stand“ ist ein Post.

## Wann gepostet wird

Poste, wenn die Zielgruppe am Schreibtisch sitzt. Für eine B2B-Zielgruppe in
einer Zeitzone ist Dienstag bis Donnerstag, 7:30 bis 9:30 Uhr Ortszeit, der
Standard. Montagnachmittag und Freitagvormittag sind die zweite Wahl. Am
Wochenende persönliche Geschichten oder gar nichts.

Aber sag es deutlich: **Tag und Uhrzeit sind weit weniger wichtig als eine
gute erste Zeile.** Wenn der Nutzer an Uhrzeiten feilt, bevor seine Hooks
funktionieren, poliert er das Falsche, und das sagst du ihm.

Richte die Uhrzeiten nach der Zeitzone der Zielgruppe, nicht nach der des
Nutzers, falls die sich unterscheiden.

## Mit wem interagieren

Stell eine Liste mit 10 Leuten zusammen, in drei Gruppen:

- **5 Reichweite:** Leute mit einem Publikum, das der Nutzer erreichen will,
  und deren Posts er wirklich etwas hinzufügen kann. Kommentieren, bevor dort
  20 Kommentare stehen, sonst sieht es keiner.
- **3 Kollegen:** gleiche Ebene, gleiche Branche. Diese Gruppe gibt zurück.
- **2 Käufer:** Leute, die wirklich kaufen könnten. Wochenlang ihre Posts
  kommentieren, bevor irgendeine Nachricht kommt, und nie in einem Kommentar
  verkaufen.

20 Minuten am Tag, vor dem Posten, nicht danach. Kommentare unter fremden
Posts sorgen dafür, dass der eigene Post ankommt.

## Ausgabe

Die Themen im Beispiel sind nur zur Veranschaulichung.

```
WOCHE AB 8. SEPTEMBER

MO  nur kommentieren  (20 Min., Liste unten)
DI  8:15 Uhr  BELEG       #17 Zeitanker          Angebote in 20 Minuten statt 5 Stunden
MI  nur kommentieren
DO  8:00 Uhr  MEINUNG     #1  Gegenthese         warum wir kostenlose Erstgespräche abgeschafft haben
FR  8:30 Uhr  WISSEN      #21 Direkter Nutzen    die 4-Zeilen-Mail, die eingeschlafene Deals zurückholt
SA  -
SO  16:00 Uhr GESCHICHTE  #9  Story-Kaltstart    die Mail „Wir haben uns für einen günstigeren Anbieter entschieden“

KOMMENTIEREN  (5 Reichweite / 3 Kollegen / 2 Käufer)
  ...

Sag „schreib Dienstag“, dann schreibe ich den Post.
```

Schreib den Plan nach `~/.claude/linkedin/plan.md` (Ordner vorher anlegen, falls
er fehlt), damit die anderen Skills
ihn lesen können. Nichts wird irgendwo eingeplant oder gepostet: Das ist ein
Plan, und der Nutzer setzt ihn um.
