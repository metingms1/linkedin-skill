#!/usr/bin/env python3
"""
humanize.py - entfernt die typischen KI-Spuren aus einem deutschen Entwurf.

Deutsche Fassung von metingms1, nach Jake Schincariols linkedin-agent-skill (MIT).

Drei Durchgänge, in dieser Reihenfolge:

  1. UNSICHTBAR  löscht Zeichen, die keine Tastatur tippt: Nullbreite-Zeichen,
                 Wortverbinder, weiche Trennstriche, BOMs, Unicode-Tag-Zeichen,
                 geschützte und schmale Leerzeichen. Sie überleben Kopieren
                 und Einfügen und sind die mechanischste KI-Spur.
  2. TYPOGRAFIE  langer Gedankenstrich -> Komma, englische Anführungszeichen
                 -> deutsche „ “, Auslassungszeichen -> drei Punkte,
                 Aufzählungspunkt -> Bindestrich.
  3. WORTLISTE   ersetzt die KI-Floskeln aus slop.json durch Alltagsdeutsch,
                 behält Groß-/Kleinschreibung und lässt Links in Ruhe.

Satzmuster (Dreier-Aufzählung, „Nicht nur X, sondern auch Y“, Hashtag-Wand)
werden nur GEMELDET, nie automatisch umgeschrieben: Einen Satz umbauen braucht
Urteilsvermögen, das ist Claudes Aufgabe, nicht die eines Regex.

Usage
  python3 humanize.py draft.txt
  python3 humanize.py draft.txt --report
  pbpaste | python3 humanize.py - --report
  python3 humanize.py draft.txt --json
  python3 humanize.py draft.txt -o clean.txt
"""

import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")


def load_lexicon(path=LEX):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _cp(spec):
    """'U+200B' -> '\\u200b';  'U+E0000-U+E007F' -> (start, end)."""
    if "-" in spec:
        a, b = spec.split("-")
        return (int(a[2:], 16), int(b[2:], 16))
    return int(spec[2:], 16)


def protect_urls(text):
    """Swap URLs for placeholders so no pass rewrites inside a link."""
    found = []

    def stash(m):
        found.append(m.group(0))
        return f"\x00URL{len(found) - 1}\x00"

    return URL_RE.sub(stash, text), found


def restore_urls(text, found):
    for i, url in enumerate(found):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def pass_invisible(text, lex):
    """Delete or space-normalise invisible characters. Returns (text, hits)."""
    hits = []
    for entry in lex["invisible"]:
        cp = _cp(entry["cp"])
        if isinstance(cp, tuple):
            pattern = "[" + re.escape(chr(cp[0])) + "-" + re.escape(chr(cp[1])) + "]"
        else:
            pattern = re.escape(chr(cp))
        n = len(re.findall(pattern, text))
        if n:
            hits.append({"name": entry["cp"] + " " + entry["name"], "count": n,
                         "action": entry["action"]})
            text = re.sub(pattern, "" if entry["action"] == "delete" else " ", text)
    # Any remaining Cf (format) character is invisible by definition.
    stray = [c for c in text if unicodedata.category(c) == "Cf"]
    if stray:
        hits.append({"name": "weitere unsichtbare Formatzeichen", "count": len(stray),
                     "action": "delete"})
        text = "".join(c for c in text if unicodedata.category(c) != "Cf")
    return text, hits


def pass_typographic(text, lex):
    hits = []
    # Englische Anführungszeichen “so” werden zu deutschen „so“.
    # Deutsche „ “ bleiben stehen: Jede deutsche Handy-Tastatur tippt sie.
    n = len(re.findall(r"“([^“”„\n]{1,300})”", text))
    if n:
        hits.append({"name": "“…” ENGLISCHE ANFÜHRUNGSZEICHEN", "count": n, "to": "„…“"})
        text = re.sub(r"“([^“”„\n]{1,300})”", r"„\1“", text)
    for entry in lex["typographic"]:
        ch = entry["from"]
        n = text.count(ch)
        if not n:
            continue
        ziel = entry["to"].strip() or "(space)"
        if ch == "—":
            ziel = "Komma (zwischen Zahlen: -)"
        elif ch == "–" and re.search(r"\s+–\s+(?!\d)", text):
            ziel = "Komma (zwischen Zahlen: -)"
        hits.append({"name": f"{ch} {entry['name']}", "count": n, "to": ziel})
        # Vor „und“, „oder“, „sowie“ wird der Strich kein Komma, sondern verschwindet.
        text = re.sub(r"[ \t]+" + re.escape(ch) + r"[ \t]+(?=(?:und|oder|sowie)\b)", " ", text)
        if ch == "—":
            text = re.sub(r"(?<=\d)\s*—\s*(?=\d)", "-", text)   # 2020—2024 -> 2020-2024
            # Zeilenumbrüche bleiben: Ein Strich am Zeilenende wird zum Komma,
            # einer am Zeilenanfang verschwindet.
            text = re.sub(r"[ \t]*—[ \t]*(?=\n|$)", ",", text)
            text = re.sub(r"(?m)^([ \t]*)—[ \t]*", r"\1", text)
            text = re.sub(r"[ \t]*—[ \t]*", ", ", text)
        elif ch == "–":
            text = re.sub(r"\s*–\s*(?=\d)", "-", text)      # 5–10  -> 5-10
            text = re.sub(r"\s+–\s+", ", ", text)            # used as em dash
            text = text.replace("–", "-")
        else:
            text = text.replace(ch, entry["to"])
    # A comma inserted before existing punctuation reads wrong.
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*\n", "\n", text)
    return text, hits


def _match_case(src, repl):
    if not repl:
        return repl
    if src.isupper() and len(src) > 1:
        return repl.upper()
    if src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def pass_lexical(text, lex):
    """Ersetzt Floskeln, die längsten zuerst, damit Wendungen vor Einzelwörtern greifen."""
    hits = []
    entries = sorted(lex["phrases"] + lex["words"],
                     key=lambda e: len(e["find"]), reverse=True)
    for entry in entries:
        find = entry["find"]
        core = re.escape(find).replace(r"\ ", r"\s+")
        if entry.get("suffix"):
            core += r"(?P<end>e|en|er|es|em)?"
        pattern = re.compile(r"\b" + core + r"\b", re.IGNORECASE)
        found = list(pattern.finditer(text))
        if not found:
            continue
        hits.append({"find": find, "replace": entry["replace"] or "(gelöscht)",
                     "count": len(found), "family": entry["family"]})
        noun = find[0].isupper()

        def swap(m, entry=entry, noun=noun):
            repl = entry["replace"]
            if entry.get("suffix") and m.group("end"):
                repl += m.group("end")
            src = m.group(0)
            if noun and not (src.isupper() and len(src) > 1):
                return repl          # Substantive sind im Deutschen immer groß
            return _match_case(src, repl)

        text = pattern.sub(swap, text)
    # Clean up after deletions.
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"(?m)^[ \t]*([,.;:])\s*", "", text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"(?m)^[ \t]+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # An em dash that became a comma, followed by a sentence connective, leaves
    # a splice ("is important, also, it's proof"). Promote it to a full stop.
    text = re.sub(r",\s*(also|trotzdem|außerdem|am Ende|deshalb)\s*,\s*",
                  lambda m: ". " + m.group(1)[0].upper() + m.group(1)[1:] + ", ", text)
    return text, hits


def scan_structures(text, lex):
    flags = []
    for s in lex["structures"]:
        try:
            pattern = re.compile(s["regex"], re.MULTILINE)
        except re.error:
            continue
        found = pattern.findall(text)
        if found:
            flags.append({"name": s["name"], "count": len(found), "fix": s["fix"]})
    # Sentence-length uniformity is structural too.
    lens = [len(s.split()) for s in SENT_RE.findall(text) if len(s.split()) > 2]
    if len(lens) >= 4:
        mean = sum(lens) / len(lens)
        var = sum((n - mean) ** 2 for n in lens) / len(lens)
        cv = (var ** 0.5) / mean if mean else 0
        if cv < 0.35:
            flags.append({
                "name": f"Alle Sätze gleich lang (Streuung {cv:.2f})",
                "count": len(lens),
                "fix": "Einen Satz halbieren, einen anderen lang laufen lassen. Maschinen schreiben gleichmäßig.",
            })
    return flags


def humanize(text, lex):
    text, urls = protect_urls(text)
    text, inv = pass_invisible(text, lex)
    text, typo = pass_typographic(text, lex)
    text, lexi = pass_lexical(text, lex)
    text = restore_urls(text, urls)
    return text.strip() + "\n", {
        "invisible": inv,
        "typographic": typo,
        "lexical": lexi,
        "structures": scan_structures(text, lex),
    }


def render_report(report, out=sys.stderr):
    def head(title):
        print(f"\n{title}\n" + "-" * len(title), file=out)

    total = sum(h["count"] for h in report["invisible"]) \
        + sum(h["count"] for h in report["typographic"]) \
        + sum(h["count"] for h in report["lexical"])

    head("HUMANIZER-BERICHT")
    print(f"{total} KI-Spuren entfernt, "
          f"{len(report['structures'])} Satzmuster zum Umschreiben markiert", file=out)

    if report["invisible"]:
        head("1. UNSICHTBARE ZEICHEN")
        for h in report["invisible"]:
            act = {"delete": "gelöscht", "space": "normales Leerzeichen"}.get(h['action'], h['action'])
            print(f"  {h['count']:>3}x  {h['name']}  -> {act}", file=out)
    if report["typographic"]:
        head("2. TYPOGRAFIE")
        for h in report["typographic"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['to']}", file=out)
    if report["lexical"]:
        head("3. FLOSKELN")
        for h in report["lexical"]:
            print(f"  {h['count']:>3}x  {h['find']}  -> {h['replace']}   [{h['family']}]", file=out)
    if report["structures"]:
        head("4. SATZMUSTER  (nicht automatisch geändert, bitte selbst umschreiben)")
        for h in report["structures"]:
            print(f"  {h['count']:>3}x  {h['name']}\n        {h['fix']}", file=out)
    if not any(report.values()):
        head("SAUBER")
        print("  Nichts zu entfernen.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Entfernt KI-Spuren aus einem deutschen Entwurf.")
    ap.add_argument("input", nargs="?", default="-", help="Datei, oder - für die Eingabe")
    ap.add_argument("-o", "--out", help="bereinigten Text in diese Datei schreiben")
    ap.add_argument("--report", action="store_true", help="zeigen, was geändert wurde")
    ap.add_argument("--json", action="store_true", help="{text, report} als JSON ausgeben")
    ap.add_argument("--lexicon", default=LEX, help="Pfad zur Wortliste slop.json")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    lex = load_lexicon(args.lexicon)
    clean, report = humanize(raw, lex)

    if args.json:
        print(json.dumps({"text": clean, "report": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(clean)
        print(f"gespeichert: {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(clean)
    if args.report:
        render_report(report)


if __name__ == "__main__":
    main()
