---
name: li-profile
description: >-
  Bewertet ein LinkedIn-Profil mit bis zu 100 Punkten nach einem Raster aus 12
  Teilen und schreibt die Teile neu, die Punkte kosten: Headline, Info,
  Berufserfahrung, Im Fokus, Hintergrundbild. Nutzen, wenn der Nutzer sein
  LinkedIn-Profil verbessern oder bewerten lassen will, „Profil optimieren“,
  „Headline neu schreiben“, „Info-Text verbessern“ sagt oder sein Profil
  einfügt und fragt, wie es wirkt. Auch bei: "optimize my profile", "score my
  LinkedIn", "rewrite my headline", "fix my about section".
---

# li-profile

Ein Profil ist kein Lebenslauf. Ein Lebenslauf beantwortet „Was hast du
gemacht?“. Ein Profil beantwortet „Sollte ich dieser Person schreiben?“, und
zwar in etwa vier Sekunden, über die Headline und die ersten zwei Zeilen im
Info-Bereich.

## Sprache

- Schreib auf Deutsch, außer in `~/.claude/linkedin/voice.md` steht eine
  andere Sprache.
- Du oder Sie kommt aus der `voice.md`. Steht dort nichts, frag einmal nach,
  wie der Nutzer seine Zielgruppe anspricht.
- Deutsche Anführungszeichen „so“, Zahlen im deutschen Format, keine langen
  Gedankenstriche.

## Eingabe

Bitte den Nutzer, Folgendes einzufügen: Headline, Info-Text, aktuelle Position
und die letzten zwei Einträge unter Berufserfahrung, dazu ob er ein
Hintergrundbild und einen Bereich „Im Fokus“ hat. Für den ersten Durchgang
reicht ein Screenshot vom oberen Profilbereich. Melde dich nicht in seinem
Namen bei LinkedIn an.

## Bewerten

Lies `rubric.json` in diesem Ordner. Zwölf Kriterien, 100 Punkte insgesamt, jedes
mit einer Beschreibung, wie die volle Punktzahl aussieht. Bewerte jedes Kriterium,
zeig die Tabelle und nenn die Summe. Sei ehrlich: Die meisten Profile landen
beim ersten Durchgang zwischen 30 und 49, und eine gnädige Bewertung nützt
niemandem.

```
PROFIL-SCORE  41/100

  Headline              3/12   nur Jobtitel, kein Ergebnis, keine Zielgruppe
  Info, erste 2 Zeilen  2/10   beginnt mit „mit Leidenschaft“
  Info, Rest            4/10   Werdegang statt Angebot
  Im Fokus              0/8    leer
  Hintergrundbild       0/6    Standard-Blau
  ...
```

## Dann neu schreiben, in dieser Reihenfolge

Behebe zuerst, was die meisten Punkte kostet. Schreib nicht alles auf einmal
neu, der Nutzer muss jeden Teil selbst einfügen.

**1. Headline (220 Zeichen).** Die Formel, die funktioniert:
`{was du für wen machst} | {Beleg} | {wie man startet}`. Nicht die
Jobbezeichnung. Und nicht „Ich helfe X dabei, Y“ als erste Wörter, so fängt
inzwischen jedes zweite Profil an. Gib drei Varianten.

**2. Info, die ersten zwei Zeilen.** Alles nach Zeile 2 steckt am Handy hinter
„mehr anzeigen“. Für die meisten Leser sind diese zwei Zeilen also der ganze
Info-Bereich. Sie müssen sagen, wem du hilfst und was sich ändert. Kein „mit
Leidenschaft“, kein „ergebnisorientiert“, keine Bio in der dritten Person,
kein Einstieg mit dem eigenen Namen.

**3. Info, der Rest.** An einen einzigen Leser gerichtet, direkt angesprochen.
Aufbau: sein Problem, was du dagegen tust, ein Beleg mit Zahl, der nächste
Schritt. Unter 1.400 Zeichen, auch wenn 2.600 erlaubt sind.

**4. Im Fokus.** Drei Einträge: der beste Post, ein Beleg (Fallstudie,
Referenz, Ergebnis), der Weg zum Kontakt. Ein leerer Bereich „Im Fokus“ kostet
acht Punkte und ist die einzige Stelle im Profil, die du komplett selbst
bestimmst.

**5. Berufserfahrung.** Jede Station bekommt eine Zeile zum
Verantwortungsbereich und zwei bis drei Stichpunkte mit Ergebnissen und
Zahlen, nicht mit Aufgaben. Alles, was älter als zehn Jahre ist, auf eine
Zeile kürzen.

**6. Hintergrundbild.** Ein Satz Positionierung und ein Weg, dich zu
erreichen. Der Standard-Farbverlauf in Blau ist das deutlichste Zeichen auf
der Seite, dass hier niemand zu Hause ist.

## Ausgabe

Erst die Bewertungstabelle, dann die neuen Texte als Blöcke zum Kopieren, in
der Reihenfolge, in der sie behoben werden sollten, jeder schon durch
`/li-human` gelaufen. Am Ende neu bewerten und den Unterschied ehrlich
zeigen: Kommt die Überarbeitung auf 88 und nicht auf 98, sag 88 und sag, was
für die restlichen Punkte fehlt. Meist sind das Empfehlungen, ein echtes
Hintergrundbild und eine Posting-Historie, und nichts davon lässt sich
herbeischreiben.

Dieser Skill speichert nichts auf LinkedIn. Der Nutzer fügt jeden Abschnitt
selbst ein.
