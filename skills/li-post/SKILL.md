---
name: li-post
description: >-
  Schreibt aus einer rohen Idee einen LinkedIn-Post mit 21 erprobten
  Hook-Formeln, in der eigenen Stimme des Nutzers und so überarbeitet, dass er
  nicht nach KI klingt. Nutzen, wenn der Nutzer einen LinkedIn-Post schreiben
  will, einen Beitrag für LinkedIn, einen Hook oder Einstieg braucht, „Post
  über X“ oder „mach daraus einen LinkedIn-Post“ sagt oder Hook-Varianten
  will. Auch bei: LinkedIn post, write a post, "turn this into a LinkedIn
  post", hook options. Liefert drei Hooks, einen fertigen Entwurf und einen
  Block zum Kopieren, der nie ohne ausdrückliches Ja veröffentlicht wird.
---

# li-post

Macht aus einer rohen Idee einen LinkedIn-Post, der klingt wie die Person, die
ihn postet.

## Sprache

- Schreib auf Deutsch, außer in `~/.claude/linkedin/voice.md` steht eine
  andere Sprache.
- Du oder Sie kommt aus der `voice.md`. Gibt es keine, nimm „du“ und sag das
  in einem Satz unter dem Post.
- Deutsche Anführungszeichen „so“, Zahlen im deutschen Format (1.140 Zeichen,
  4.200 €), keine langen Gedankenstriche.

## Bevor du schreibst

1. Lies `~/.claude/linkedin/voice.md`, falls es die Datei gibt. Sie ist das
   Stimmprofil des Nutzers: wie er redet, was er nie sagen würde, für wen er
   schreibt. Gibt es sie nicht, halt den ersten Post nicht auf: Schreib ihn
   schlicht und natürlich, in kurzen Sätzen, ohne Stil zu erfinden. Biete unter
   dem fertigen Post in einem Satz an: „Schick mir drei Posts, die du selbst
   geschrieben hast, dann lege ich deine voice.md an und jeder weitere Post
   klingt nach dir.“ Die Vorlage dafür liegt in diesem Ordner
   (`voice-vorlage.md`). Hat der Nutzer schon eigene Posts in den Chat gelegt,
   leite die Stimme gleich daraus ab und schreib die Datei.
2. Lies `hooks.json` in diesem Ordner. Alle 21 Formeln, mit Vorlagen,
   ausgefüllten Beispielen, wofür jede taugt und woran jede meistens scheitert.
3. Ist die Idee dünn, etwa „Post über KI“, dann füll sie nicht mit Luft auf.
   Stell eine gebündelte Frage: Was ist passiert, wem, und was hat es gekostet
   oder gebracht? Ein Post braucht eine konkrete, wahre Sache. Hol sie dir,
   bevor du schreibst.

## Der Aufbau

LinkedIn belohnt Verweildauer, Speichern und Kommentare, in dieser
Reihenfolge. Deshalb:

```
Zeile 1    der Hook. Allein. Muss die Kürzung bei ca. 140 Zeichen am Handy überleben.
Zeile 2    die Auflösung von Zeile 1, kein Anlauf für Zeile 3.
Hauptteil  kurze Absätze mit 1 bis 3 Zeilen, zwischen allen eine Leerzeile.
           Keine Textwand. Der Weißraum ist das Format.
Die Wende  eine Zeile, die alles davor neu einordnet.
Schluss    eine konkrete Frage oder eine Aufforderung. Nie beides.
```

Länge: 900 bis 1.300 Zeichen sind der Arbeitsbereich für einen Textpost. Unter
400 liest sich wie ein Gedanke, nicht wie ein Post. Über 2.000 muss sich jede
Zeile verdienen, und Zeile 2 muss den Tipp auf „mehr anzeigen“ wert sein.

## Der Ablauf

**1. Wähl drei Hooks, nicht einen.** Lass die Idee durch `hooks.json` laufen
und nimm die drei Formeln, die wirklich passen. Drei verschiedene Formeln,
nicht drei Varianten derselben. Zeig sie als drei nummerierte Zeilen und sag in
einem Satz, welchen du nehmen würdest und warum.

**2. Schreib den ganzen Post** mit dem stärksten Hook.

**3. Mach ihn menschlich.** Schick den Entwurf durch den Humanizer, bevor du
ihn zeigst: als Datei ablegen, dann
`python3 ~/.claude/skills/li-human/humanize.py entwurf.txt --report` und
`python3 ~/.claude/skills/li-human/detect.py entwurf.txt` ausführen (Ablauf in
`~/.claude/skills/li-human/SKILL.md`; als Plugin installiert liegt `li-human`
neben diesem Ordner). Markierte Sätze schreibst du selbst um. Jeder Post aus diesem Skill geht so raus. Das ist kein optionaler
Zusatzschritt, sondern der Grund, warum sich der Entwurf überhaupt lohnt.

**4. Gib den Block aus.** Fertig zum Kopieren, in einem Codeblock, genau so,
wie er eingefügt werden soll. Darunter:

```
POST FERTIG
Hook:      #17 Zeitanker
Länge:     1.140 Zeichen
Humanizer: 6 KI-Spuren entfernt, Mensch-Wert 84 BESTANDEN
Posten am: Dienstag, 8:15 Uhr (aus ~/.claude/linkedin/plan.md von /li-plan, sonst ein Vorschlag: Di bis Do, 7:30 bis 9 Uhr)

Antworte „ja“, dann trage ich ihn ins Log ein. Oder sag mir, was ich ändern soll.
```

**5. Veröffentliche nie.** Dieser Skill liefert Text. Der Nutzer postet ihn
selbst. Bei „ja“ hängst du den Post an `~/.claude/linkedin/log.md` an (Ordner
vorher anlegen, falls er fehlt), mit
Datum, verwendetem Hook und erster Zeile, damit `/li-audit` später einen
Verlauf hat.

## Regeln, die den Unterschied machen

- **Ein Gedanke pro Post.** Hat der Entwurf zwei, hast du zwei Posts. Sag das.
- **Zahlen statt Adjektive.** „4.200 €“ schlägt „eine Menge“. Hat der Nutzer
  keine Zahl genannt, setz `{{deine Zahl}}` ein und frag unter dem Entwurf
  einmal danach, statt um die Lücke herumzuschreiben.
- **Kein Engagement-Köder.** „Was meint ihr?“ und „Seht ihr das auch so?“ sind
  tot. Die Schlussfrage muss eine sein, die nur dieser Post stellen kann.
- **Höchstens drei Hashtags**, ganz unten, und nur echte Themen, denen jemand
  folgt.
- **Keine Links im Post.** LinkedIn drosselt Posts mit externen Links. Pack den
  Link in den ersten Kommentar und sag das in der Zusammenfassung.
- **Nie etwas erfinden.** Keine ausgedachten Kennzahlen, Kunden, Umsätze oder
  Ergebnisse unter dem Namen des Nutzers, auch keine erfundenen Beispielwerte.
  Fehlt eine Zahl, bleibt der Platzhalter `{{deine Zahl}}` im Entwurf stehen
  und du weist darauf hin.

## Beispiel

Die Zahlen hier sind nur zur Veranschaulichung.

```
/li-post wir haben ein internes Tool gebaut, das die Angebotserstellung von 5 Stunden auf 20 Minuten verkürzt hat
```

```
HOOKS
1. #17 Zeitanker          Für ein Angebot habe ich früher 5 Stunden gebraucht. Heute sind es 20 Minuten.
2. #12 Der Vergleich      Eine Angebotssoftware für 12.000 € im Jahr gegen ein Wochenende und eine Vorlage. Das Wochenende hat gewonnen.
3. #3  Fehler-Geständnis  Zwei Jahre lang habe ich Kunden Stunden berechnet, die ich mit Formatieren verschwendet habe.

Ich nehme #17: Das Verhältnis ist glaubwürdig und die Zahl gehört dir.
```
