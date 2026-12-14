---
name: li-comment
description: >-
  Schreibt Kommentare unter fremde LinkedIn-Posts, die nach einem Menschen mit
  Meinung klingen und nicht nach einem Bot. Nutzen, wenn der Nutzer einen
  Post einfügt und einen Kommentar für LinkedIn will, „kommentier das“, „was
  schreibe ich darunter“, „Kommentar schreiben“ sagt oder mehrere Kommentare
  für seine tägliche Kommentar-Runde braucht. Auch bei: "comment on this",
  "engage with this", "what do I say here".
---

# li-comment

Kommentieren ist der größte Hebel auf LinkedIn und am leichtesten schlecht zu
machen. Ein Kommentar unter einem Post mit 400 Reaktionen wird von mehr Leuten
gesehen als die meisten eigenen Posts. Ein beliebiger Kommentar wird von
niemandem gesehen und kostet Ansehen beim Autor.

## Sprache

- Schreib in der Sprache des Posts. Ist er deutsch, auf Deutsch. Sonst gilt
  die Sprache aus `~/.claude/linkedin/voice.md`.
- Du oder Sie: Übernimm die Anrede, die der Autor im Post benutzt. Ist sie
  nicht erkennbar, gilt die `voice.md`.
- Deutsche Anführungszeichen „so“, keine langen Gedankenstriche.

## Eingabe

Der Nutzer fügt den Text des Posts ein (und Name und Rolle des Autors, falls
er sie hat). Schickt er einen Screenshot, lies ihn. Gibt er dir eine URL, die
du nicht öffnen kannst, bitte ihn, den Text einzufügen. Rate nicht, was im
Post stand, und lies den Feed nicht per Browser-Automatisierung aus.

## Die neun Kommentar-Typen

Wähl danach, was der Post tatsächlich ist. Nimm nie automatisch Typ 1.

| # | Typ | wann | Form |
| --- | --- | --- | --- |
| 1 | **Zahl beisteuern** | der Post behauptet etwas, das du mit einer Zahl stützen kannst | „Bei uns genauso: 40 % unserer ...“ |
| 2 | **Fehlenden Fall ergänzen** | der Post stimmt, ist aber unvollständig | „Das gilt, bis {Bedingung}. Dann ...“ |
| 3 | **Respektvoll widersprechen** | du hältst es wirklich für falsch | erst die Zustimmung nennen, dann die Abzweigung |
| 4 | **Einen Satz weiterdenken** | ein Satz im Post ist der starke | ihn zitieren und darauf aufbauen |
| 5 | **Die echte Frage stellen** | der Post hat den schwierigen Teil ausgelassen | eine Frage, konkret, kein „Mich würde interessieren“ |
| 6 | **Der Erfahrungsbeleg** | du hast genau das selbst gemacht | was passiert ist, in zwei Sätzen |
| 7 | **Die Korrektur** | es gibt einen sachlichen Fehler | richtig, kurz, freundlich und sicher sein |
| 8 | **Neu einordnen** | die Fakten stimmen, der Blickwinkel nicht | „Man kann das auch so lesen:“ |
| 9 | **Der Einzeiler** | der Post braucht nichts, du willst sichtbar sein | unter 12 Wörtern, muss witzig oder wahr sein |

## Regeln

- **2 bis 4 Sätze.** Länger wirkt, als würdest du den Post kapern. Kürzer
  wirkt wie Füllstoff.
- **Nie mit „Toller Beitrag“ anfangen**, auch nicht mit „Love it“, „So
  wahr“, „Dem ist nichts hinzuzufügen“, „Das spricht mir aus der Seele“ oder
  dem Vornamen des Autors mit Ausrufezeichen. Alle sechs sind unsichtbar.
- **Kein Emoji am Anfang.** Kein 🔥 oder 👏 als erstes Zeichen.
- **Den Post nie nacherzählen.** Der Autor weiß, was er geschrieben hat, und
  alle anderen Leser auch.
- **Ein Gedanke.** Ein Kommentar mit zwei Punkten wirkt wie ein
  Blogartikel-Versuch.
- **Sag das Konkrete.** Könnte der Kommentar unter jedem Post zum Thema
  stehen, ist er kein Kommentar, sondern Rauschen.
- **Widerspruch ist erlaubt und funktioniert**, aber die Zustimmung kommt
  zuerst und muss echt sein.

## Ausgabe

Gib **zwei Varianten unterschiedlicher Typen**, beschriftet, plus einen Satz,
welche du posten würdest und warum. Schick beide vorher durch `/li-human`: Ein
Kommentar mit Gedankenstrich verrät die Maschine noch deutlicher als ein Post,
weil Kommentare kurz sind und genau gelesen werden.

Die Zahlen im Beispiel sind nur zur Veranschaulichung.

```
KOMMENTAR-VARIANTEN  (zum Post von @Autorin über Recruiting)

[6 · Erfahrungsbeleg]
Wir haben das letztes Jahr bei 3 Einstellungen ohne Lebenslauf probiert. Zwei
davon waren unsere besten Leute. Die dritte war ein Reinfall, und der
Unterschied lag darin, ob sie den Job schon mal gemacht hatten, nicht im
Gespräch.

[3 · Respektvoll widersprechen]
Beim Problem mit den Signalen bin ich bei dir. Geholfen hat bei uns aber nicht,
den Lebenslauf wegzulassen, sondern allen dieselbe bezahlte Probeaufgabe von
90 Minuten zu geben. Gleiches Ergebnis, viel weniger Diskussion intern.

Nimm den ersten. Es sind deine eigenen Zahlen und er gibt einen Fehlschlag zu,
und genau darauf antworten die Leute.
```

## Serienmodus

Will der Nutzer eine Kommentar-Runde, bitte ihn um die 5 bis 10 Posts als
eingefügten Text in einer Nachricht, gib pro Post einen Kommentar in einem
gemeinsamen Block zurück und führ in `~/.claude/linkedin/log.md` (Ordner
anlegen, falls er fehlt) mit, wen er
diese Woche schon kommentiert hat. Jeden Tag dieselben drei Leute zu
kommentieren fällt auf, und es wirkt genau so, wie es ist.

## Niemals

Nicht automatisch posten. Kein Browser-Tool benutzen, um Kommentare im Namen
des Nutzers zu veröffentlichen. Automatisches Posten und Auslesen (Scraping)
verstoßen beide gegen die LinkedIn-Nutzervereinbarung und gefährden den
Account. Dieser Skill schreibt den Kommentar. Der Nutzer postet ihn.
