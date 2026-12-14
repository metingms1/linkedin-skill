---
name: li-audit
description: >-
  Rückblick auf das, was der Nutzer schon veröffentlicht hat: welche Posts
  wirklich funktioniert haben, warum, und womit er aufhören sollte. Nutzen,
  wenn der Nutzer seine LinkedIn-Statistiken oder alte Posts einfügt und
  fragt „was funktioniert“, „warum ist der Post gefloppt“, „analysier meine
  LinkedIn-Zahlen“, „prüf meine Inhalte“, oder wissen will, worauf er setzen
  soll. Auch bei: "what's working", "why did this flop", "read my analytics",
  "audit my content".
---

# li-audit

Die einzige ehrliche Quelle dafür, was bei einem Account funktioniert, ist
dieser Account. Jede Regel aus jedem LinkedIn-Ratgeber, auch die in diesem
Paket, ist nur eine Annahme. Die letzten 30 Posts des Nutzers sind der Beweis.

## Sprache

- Schreib die Auswertung auf Deutsch, außer in `~/.claude/linkedin/voice.md`
  steht eine andere Sprache. Du oder Sie ebenfalls aus der `voice.md`.
- Deutsche Anführungszeichen „so“, Zahlen und Prozente im deutschen Format
  (8,1 %, 1.940), keine langen Gedankenstriche.

## Eingabe

Frag nach dem, was der Nutzer hat:

- Den Export der Post-Statistiken (LinkedIn: Statistiken -> Inhalte ->
  Exportieren). CSV.
- Oder einen Screenshot pro Post mit Impressionen, Reaktionen, Kommentaren,
  Reposts.
- Oder einfach die Posts und ihre Reaktionen. Für einen ersten Durchgang
  reicht das.

Lies außerdem `~/.claude/linkedin/log.md`, falls es die Datei gibt. Dort steht,
welche Hook-Formel jeder Post benutzt hat.

## Was du wirklich misst

Reine Impressionen sind die unbrauchbarste Zahl auf der Seite, weil sie vor
allem davon abhängen, wie viele Leute dem Nutzer schon folgen. Rechne
stattdessen diese Werte aus und zeig den Rechenweg:

| Kennzahl | Rechnung | Was sie dir sagt |
| --- | --- | --- |
| **Interaktionsrate** | (Reaktionen + Kommentare + Reposts) / Impressionen | ob der Post seine Reichweite verdient hat |
| **Kommentarquote** | Kommentare / Reaktionen | ob er etwas ausgelöst hat oder nur ein Nicken bekam |
| **Reichweiten-Faktor** | Impressionen / Follower | ob er über das bestehende Publikum hinausging |
| **Speicher-/Sende-Rate** | falls verfügbar | der stärkste einzelne Hinweis auf künftige Reichweite |

Sortier nach Interaktionsrate und Reichweiten-Faktor, nicht nach Impressionen.
Ein Post mit 900 Impressionen und 40 Kommentaren hat den mit 12.000
Impressionen und 6 Kommentaren geschlagen.

## Dann das Muster finden

Leg die Top 5 und die Flop 5 nebeneinander und such, was sie wirklich
unterscheidet. Sei bereit, zu einem Ergebnis zu kommen, das dem Nutzer nicht
gefällt:

- Hook-Formel. Welche Nummern aus `hooks.json` stehen in den Top 5?
- Format. Text, Dokument, Bild, Video.
- Länge.
- Thema.
- Wochentag und Uhrzeit. Das prüfst du **zuletzt**, und nur, wenn die anderen
  vier nichts zeigen. Es ist fast nie die Ursache, und genau da hätten die
  Leute sie gern.
- Kommentare in der ersten Stunde. Posts, bei denen der Nutzer innerhalb
  einer Stunde geantwortet hat, gegen die anderen.

Formulier jedes Ergebnis als Aussage mit Beleg und sag, wie sicher es ist. Bei
30 Posts kannst du ein Muster sehen. Bei 6 nicht, und dann sagst du genau das,
statt eins zu erfinden.

## Ausgabe

Die Zahlen hier sind nur ein Beispiel.

```
AUDIT  ·  31 Posts  ·  12. Juni bis 5. Sept.

TOP 5 NACH INTERAKTIONSRATE
  8,1 %  #3  Fehler-Geständnis   „18.000 € hat mich ein fehlender Vertrag gekostet“   1.940 Imp.
  6,4 %  #20 Bewusst verzichtet  „Ich habe meinem bestzahlenden Kunden gekündigt“     2.210 Imp.
  ...

FLOP 5
  0,4 %  #5  Listen-Versprechen  „7 Tools, die jeder Gründer braucht“                11.400 Imp.
  ...

WAS DIE DATEN SAGEN
1. Posts, in denen du schlecht ausgesehen hast: im Schnitt 6,2 % gegen 1,1 %
   bei allem anderen. n=6. Das ist dein stärkstes Signal, und es ist eindeutig.
2. Tool-Listen bringen Impressionen und sonst nichts. Hohe Reichweite, keine
   Kommentare, keine Anfragen. Drei deiner Flop 5.
3. Der Wochentag zeigt nichts. Dein Dienstag-Schnitt und dein Freitag-Schnitt
   liegen im Rauschen. Hör auf, daran zu drehen.

STOPP: Listen über Tools.
MEHR DAVON: Posts mit einem Preis, den du selbst bezahlt hast, und einer Zahl.
```

Dann gib die Ergebnisse an `/li-plan` weiter, damit der Plan für nächste Woche
auf den eigenen Daten des Nutzers steht und nicht auf Standardwerten.
