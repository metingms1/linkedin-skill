# Der deutsche LinkedIn-Skill für Claude

11 kostenlose Claude-Skills, die deine LinkedIn-Texte schreiben. Auf Deutsch.
Kostenlos, MIT-Lizenz, keine Anmeldung, kein API-Schlüssel, nichts zu verbinden.

Einer schreibt deine Posts nach 21 Hook-Formeln. Einer kommentiert die Posts
anderer Leute. Einer beantwortet die Kommentare unter deinen Posts. Einer
bewertet dein Profil mit bis zu 100 Punkten und schreibt neu, was Punkte kostet.
Einer plant deine Woche: was du postest, wann und bei wem du kommentierst.

Und einer ist der Humanizer. Der sorgt dafür, dass der Rest brauchbar ist. Er
entfernt lange Gedankenstriche, deutsche KI-Floskeln („darüber hinaus“,
„ganzheitlich“, „Gamechanger“) und unsichtbare Zeichen aus dem Entwurf und
bewertet ihn dann mit fünf Prüfungen, bevor du ihn siehst.

**Nichts wird gepostet, bevor du Ja sagst.** Die Skills schreiben. Posten tust du.

Deutsche Fassung von [Metin](https://metingms.de) ([@metingms1 auf Instagram](https://www.instagram.com/metingms1/)).
Das Original stammt von [Jake Schincariol](https://github.com/Jakeschincariol/linkedin-agent-skill),
er hat die eigentliche Arbeit gemacht. Diese Fassung übersetzt alle 11 Skills,
schreibt die Beispiele für den deutschsprachigen Markt neu und baut den
Humanizer fürs Deutsche um (siehe unten).

## Installieren in 30 Sekunden

1. Öffne die **Claude-App** am Computer und klick oben auf **Code**. Lass unter
   dem Eingabefeld **Local** ausgewählt und wähl einen Ordner.
2. Füg diesen Text ein und schick ihn ab:

```
https://github.com/metingms1/linkedin-skill
Installiere diesen Skill und prüfe danach, ob /li-post funktioniert.
```

3. Starte einen neuen Code-Chat und probier es aus: *Schreib mir einen
   LinkedIn-Post über* und deine Idee.

Du brauchst ein bezahltes Claude-Abo (Pro oder höher), weil der Code-Bereich
im kostenlosen Plan fehlt. Es muss **Code** sein: In einem normalen Chat
installiert der Link nichts.

### Was „Installiere diesen Skill“ macht

Claude kopiert die 11 Ordner `skills/li-*` nach `~/.claude/skills/` und legt
den Ordner `~/.claude/linkedin/` an (dort landen später deine Stimme, dein Plan
und dein Log). Dort findet Claude Code persönliche Skills in jeder Sitzung. Von
Hand geht das so:

```bash
git clone https://github.com/metingms1/linkedin-skill.git
mkdir -p ~/.claude/skills ~/.claude/linkedin
cp -r linkedin-skill/skills/li-* ~/.claude/skills/
```

Oder als Plugin, direkt in Claude Code:

```
/plugin marketplace add metingms1/linkedin-skill
/plugin install linkedin-skill
```

Danach:

- **Neue Skills erscheinen in einem neuen Code-Chat.** Zeigt `/li-` nichts an,
  starte einen neuen Chat.
- **Der Humanizer braucht Python 3.** Auf dem Mac prüfst du das mit
  `python3 --version`. Fehlt es, bietet Apple die Installation kostenlos an.
- **Nimm dir 10 Minuten für deine Stimme.** Gib Claude drei deiner eigenen
  Posts und sag „schreib meine voice.md daraus“. Jeder Skill liest diese Datei.
  Ohne sie klingt alles wie bei allen anderen.

Alles wieder entfernen: `rm -rf ~/.claude/skills/li-* ~/.claude/linkedin`

## Die elf Skills

| Befehl | was er macht |
| --- | --- |
| `/li-post` | Aus einer Idee wird ein Post. Drei Hooks aus [21 Formeln](skills/li-post/hooks.json), ein fertiger Entwurf, vor dem Zeigen durch den Humanizer. |
| `/li-comment` | Kommentare unter fremden Posts. Neun Arten, passend zum Post. Nie „Toller Beitrag!“. |
| `/li-reply` | Antworten unter deinen eigenen Posts. Sortiert jeden Kommentar (Interessent, Inhalt, Kollege, Zuspruch, Rauschen) und antwortet in dieser Reihenfolge. |
| `/li-profile` | Bewertet dein Profil nach [12 Punkten](skills/li-profile/rubric.json) mit bis zu 100 Punkten und schreibt das Wichtigste zuerst neu. |
| `/li-plan` | Deine Woche: was du postest, wann, und bei welchen 10 Leuten du dich zeigst. |
| `/li-human` | **Der Humanizer.** Entfernt KI-Spuren und bewertet den Text mit fünf Prüfungen. |
| `/li-carousel` | Dokument-Posts Folie für Folie, mit einem Titelblatt, das zum Wischen bringt, und dem PDF zum Hochladen. |
| `/li-repurpose` | Aus einem Video, Newsletter oder Transkript wird eine Woche Posts. |
| `/li-dm` | Die Vernetzungsnachricht (200 Zeichen), die erste Nachricht und zwei Nachfassungen. |
| `/li-inbox` | Sortiert deinen Posteingang: Interessent, Recruiter, Kollege, Anfrage, Spam. |
| `/li-audit` | Wertet deine bisherigen Posts aus, nach Interaktionsrate, nicht nach Aufrufen. |

## Der Humanizer, auf Deutsch

`/li-human` bringt zwei Python-Skripte ohne Zusatzpakete mit. Sie laufen auf
deinem Rechner, mit deinem Text, nichts wird hochgeladen.

```bash
python3 skills/li-human/humanize.py entwurf.txt --report   # bereinigen, jede Änderung zeigen
python3 skills/li-human/detect.py entwurf.txt              # bewerten, fünf Prüfungen
python3 skills/li-human/detect.py vorher.txt nachher.txt   # Unterschied zeigen
```

**Was automatisch rausfliegt:**

- **Unsichtbare Zeichen**, die keine Tastatur tippt und die Kopieren überleben.
- **Typografie:** langer Gedankenstrich wird Komma, englische “Anführungszeichen”
  werden deutsche „Anführungszeichen“, … wird zu drei Punkten.
- **Über 80 deutsche KI-Floskeln**, ersetzt durch Alltagsdeutsch, mit den
  richtigen Endungen (ganzheitliche → umfassende). Die Liste steht in
  [`slop.json`](skills/li-human/slop.json) und gehört dir.

**Was markiert statt geändert wird:** „Nicht nur X, sondern auch Y“, „Es geht
nicht um X. Es geht um Y.“, Dreier-Aufzählungen, „Das Ergebnis?“ als eigene
Zeile, Hashtag-Wände, „Was denkt ihr?“, gleich lange Sätze. Einen Satz umbauen
braucht Urteilsvermögen, das macht Claude, kein Suchmuster.

**Was fürs Deutsche anders ist als im Original:** Im Deutschen ist jedes
Substantiv groß, deshalb zählen nur Marken, Abkürzungen und @-Namen als Namen.
Statt englischer Kurzformen zählen Alltagswörter („hab“, „mal“, „ehrlich
gesagt“). Deutsche Anführungszeichen „ “ gelten als menschlich, weil jede
deutsche Handy-Tastatur sie tippt.

**Die fünf Prüfungen**, 0 bis 100, höher ist menschlicher:

| Prüfung | was sie misst |
| --- | --- |
| SATZRHYTHMUS | wie stark die Satzlängen schwanken. KI schreibt gleichmäßig. |
| KONKRETHEIT | Zahlen, Beträge, Marken pro 100 Wörter |
| FLOSKELN | Treffer aus der Wortliste pro 100 Wörter |
| FINGERABDRUCK | unsichtbare Zeichen, Gedankenstriche, englische Anführungszeichen |
| STIMME | Alltagswörter, ich/du/wir, KI-Satzmuster |

Ein typischer KI-Post kommt auf rund 24 Punkte (VERDÄCHTIG). Nach dem
Bereinigen steigt der Wert. Den Rest bis BESTANDEN schafft das Umschreiben der
markierten Sätze, und genau das überlässt das Skript absichtlich Claude und dir.

## Das Kleingedruckte, der ehrliche Teil

**Diese Skills posten nicht auf LinkedIn, und das sollen sie auch nicht.**
Automatisches Posten, Kommentieren oder Auslesen über den Browser oder fremde
Tools verstößt gegen die [LinkedIn-Nutzervereinbarung](https://www.linkedin.com/legal/user-agreement)
und kann zur Sperre deines Kontos führen. Darum endet jeder Skill gleich: mit
einem fertigen Text zum Kopieren. Du fügst ihn ein.

**Die fünf Prüfungen sind lokale Regeln, keine Detektor-Dienste.** Sie sind
nach den Signalen gebaut, auf die öffentliche KI-Detektoren achten, und laufen
komplett bei dir. Sie sind nicht GPTZero, Originality oder Turnitin und können
deren Urteil nicht versprechen. „Garantiert nicht erkennbar“ kann dir niemand
ehrlich verkaufen.

**Die unsichtbaren Zeichen sind echt, aber nur ein kleiner Teil.** Entfernt
werden Formatzeichen, die in generiertem Text landen. Das ist kein Knacken
eines Wasserzeichens.

**Nichts wird erfunden.** Keine ausgedachten Zahlen, Kunden oder Ergebnisse
unter deinem Namen. Fehlt eine Zahl, steht `{{deine Zahl}}` im Entwurf.

## Dateien

```
skills/li-post/hooks.json        21 Hook-Formeln: Vorlage, Beispiel, wofür, woran sie scheitert
skills/li-human/slop.json        die deutsche Wortliste: Floskeln, unsichtbare Zeichen, Satzmuster
skills/li-human/humanize.py      die drei Reinigungsdurchgänge
skills/li-human/detect.py        die fünf Prüfungen
skills/li-profile/rubric.json    die 100-Punkte-Profilbewertung
templates/voice.md               deine Stimme. Zuerst ausfüllen.
```

## Urheber

Original: Jake Schincariol, [github.com/Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill), [opusjake.ai](https://opusjake.ai).
Deutsche Fassung: Metin, [metingms.de](https://metingms.de), Instagram [@metingms1](https://www.instagram.com/metingms1/).

## Lizenz

MIT. Nimm es, ändere es, gib es weiter.
