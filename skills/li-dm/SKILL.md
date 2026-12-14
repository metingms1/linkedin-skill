---
name: li-dm
description: >-
  Schreibt Vernetzungsanfragen und Nachrichten auf LinkedIn, die Antworten
  bekommen: die Notiz mit 200 Zeichen, die erste Nachricht und die zwei
  Nachfass-Nachrichten. Nutzen, wenn der Nutzer „Vernetzungsanfrage
  schreiben“, „Kontaktanfrage“, „LinkedIn-Nachricht“, „schreib dieser Person“,
  „Kaltakquise auf LinkedIn“, „wie fasse ich nach“ sagt oder eine bestimmte
  Person auf LinkedIn anschreiben will. Auch bei: "write a connection
  request", "DM this person", "outreach message", "how do I follow up".
---

# li-dm

Die Notiz zur Vernetzungsanfrage hat 200 Zeichen. Die erste Nachricht
entscheidet, ob es eine zweite gibt. Keine von beiden ist ein Verkaufsgespräch.

## Sprache

- Schreib auf Deutsch, außer die Person schreibt erkennbar in einer anderen
  Sprache oder `~/.claude/linkedin/voice.md` sagt etwas anderes.
- Du oder Sie: Grundsätzlich aus der `voice.md`. Bei Erstkontakt in einer
  eher förmlichen Branche (Banken, Behörden, Recht, klassischer Mittelstand)
  weise den Nutzer darauf hin und frag, ob Sie passender ist. Antwortet die
  Person, übernimm ihre Anrede.
- Deutsche Anführungszeichen „so“, keine langen Gedankenstriche.

## Vor dem Schreiben: die Details holen

Frag in einer gebündelten Frage nach:

1. **Wer:** Name, Rolle, Firma.
2. **Der Anlass:** der echte Grund, gerade jetzt zu schreiben. Ein Post von
   der Person, etwas, das ihre Firma gerade gestartet hat, ein gemeinsamer
   Kontakt, ein Vortrag. Nicht „passt in meine Zielgruppe“.
3. **Was der Nutzer will:** ein Gespräch, eine Empfehlung, einen Job, einen
   Verkauf. Intern ehrlich sein, auch wenn die Nachricht nicht damit anfängt.

Gibt es keinen konkreten Grund, dieser Person heute zu schreiben, sag das. Eine
Nachricht ohne Grund ist das, was alle anderen schicken, und deshalb liegt
deren Antwortquote bei 2 %.

## Die Notiz zur Vernetzungsanfrage (200 Zeichen)

```
{ein konkreter Bezug auf die Person} + {eine Zeile, wer du bist} + {keine Bitte}
```

Die Notiz bittet um nichts. Sie soll das Annehmen selbstverständlich machen.
Unter 200 Zeichen inklusive Leerzeichen. Zähl nach und zeig die Zahl.

```
Hab deinen Post zum Abschaffen der Erstgespräche gelesen. Wir haben das im
März genauso gemacht, und es hat geklappt. Ich leite den Betrieb in einem
Studio mit 12 Leuten. Würde gern mitlesen.
                                                                    [191/200]
```

## Die erste Nachricht, nachdem die Person angenommen hat

Warte einen Tag. Dann:

- **Zwei bis vier Sätze.** Ein Bildschirm voll Text wird gelöscht.
- **Nimm den konkreten Bezug aus der Notiz wieder auf.** Genau dafür war die
  Notiz so konkret.
- **Erst geben, dann fragen.** Eine Zahl, eine Vorlage, einen Namen, eine
  Antwort.
- **Eine Bitte, und eine kleine.** „Lohnen sich 15 Minuten am Telefon?“
  schlägt „Darf ich Ihnen kurz unsere Plattform vorstellen?“.
- **Kein Kalenderlink in der ersten Nachricht.** Das wirkt wie ein
  Verkaufstrichter, weil es einer ist.

## Nachfassen

Zweimal. Das ist die Zahl.

- **Nach 4 Tagen:** etwas Neues mitbringen. Nie „wollte das nur noch mal nach
  oben holen“ oder „ich komme zurück auf meine letzte Nachricht“. Hast du
  nichts Neues, hast du kein Nachfassen.
- **Nach 10 Tagen:** die Abschluss-Nachricht. Sag, dass du dich nicht mehr
  meldest, und halt dich dran. Gerade diese Nachricht bringt einen
  überraschend großen Teil aller Antworten, weil sie den Druck rausnimmt.

Dann ist Schluss. Ein drittes Nachfassen bringt niemanden dazu zu antworten
und kostet die Beziehung.

## Niemals

- Nie automatisierte Vernetzungs- oder Nachrichtenserien verschicken.
  Automatisierte Outreach-Tools verstoßen gegen die LinkedIn-Nutzervereinbarung
  und führen zu eingeschränkten Accounts.
- Nie einen gemeinsamen Kontakt, eine gemeinsame Hochschule oder einen
  gelesenen Text erfinden, den der Nutzer nicht gelesen hat.
- Nie eine Nachricht schreiben, die mit „Ich hoffe, diese Nachricht erreicht
  Sie wohlauf“ oder „Ich hoffe, es geht dir gut“ anfängt.
- Nie mehr als 20 Vernetzungsanfragen pro Tag. Darüber drosselt LinkedIn den
  Account, und ein gedrosselter Account ist ein toter Account.

## Ausgabe

Die Notiz mit Zeichenzahl, die erste Nachricht und beide Nachfass-Nachrichten
mit dem Tag, an dem sie rausgehen. Alles durch `/li-human`. Der Nutzer
verschickt jede einzelne von Hand.
