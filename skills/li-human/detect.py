#!/usr/bin/env python3
"""
detect.py - fünf Prüfungen, die bewerten, wie sehr ein deutscher Entwurf nach KI aussieht.

Deutsche Fassung von metingms1, nach Jake Schincariols linkedin-agent-skill (MIT).
Angepasst ans Deutsche: Substantive sind immer groß (zählen nicht als Namen),
Alltagssprache statt englischer Kurzformen, deutsche Pronomen und Zahlwörter,
deutsche Anführungszeichen „ “ gelten als menschlich.

What this is:  five local heuristics modelled on the signals public AI
detectors actually measure - sentence-length variation, concreteness, stock
vocabulary, typographic fingerprint, and voice. Every score is computed on
your machine from the text alone. Nothing is uploaded.

What this is NOT:  GPTZero, Originality, Copyleaks, Winston or Turnitin.
It does not call their APIs and it cannot promise their verdict. It catches
the things they all key on, which is why fixing them tends to move their
numbers too - but the only honest claim is the one on this line.

Each check returns a HUMAN score from 0 to 100. Higher is better.

Usage
  python3 detect.py draft.txt
  pbpaste | python3 detect.py -
  python3 detect.py draft.txt --json
  python3 detect.py before.txt after.txt      # compare two drafts
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß']+")
# Alltagssprache: so schreibt ein Mensch, eine KI fast nie.
CONTRACTIONS = re.compile(
    r"\b\w+'s\b|\b(?:hab|hätt|wär|würd|nen|nem|ner|grad|mal|halt|eben|echt|ehrlich gesagt|"
    r"klar|okay|ok|naja|tja|krass|bisschen|kurz|ziemlich|irgendwie|eigentlich)\b", re.IGNORECASE)
PRONOUNS = re.compile(
    r"\b(ich|mich|mir|mein|meine|meinen|meinem|meiner|meines|wir|uns|unser|unsere|unseren|"
    r"du|dich|dir|dein|deine|deinen|deinem|deiner|ihr|euch|euer|eure)\b", re.IGNORECASE)
NUMBERS = re.compile(r"\b\d[\d,.]*\s?(?:%|€|Euro|Uhr|Std|Stunden|Minuten|Tage|Wochen|Monate|Jahre)?|\d\s?€")
# Im Deutschen ist jedes Substantiv groß. Als Name zählt deshalb nur, was wie
# eine Marke aussieht: CamelCase (LinkedIn, ChatGPT), Abkürzungen (KI, SAP, CEO)
# und @-Namen.
PROPER = re.compile(r"\b[A-ZÄÖÜ][a-zäöüß]+[A-Z][A-Za-z]*\b|\b[A-ZÄÖÜ]{2,6}\b|@\w+")
NUMBER_WORDS = re.compile(
    r"\b(?:zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|zwanzig|dreißig|"
    r"vierzig|fünfzig|hundert|tausend|millionen?|dutzend)\b", re.IGNORECASE)


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """Map value onto 0-100 where `human` -> 100 and `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def check_burstiness(text):
    """Humans vary sentence length hard. Models write even."""
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 4:
        return 50.0, "zu kurz zum Bewerten"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"Streuung {cv:.2f} über {len(lens)} Sätze (Ziel 0,55+)".replace(".", ",", 1)


def check_specificity(text):
    """Numbers, names and concrete nouns. Slop is abstract."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Bewerten"
    per100 = 100 / len(w)
    # {{deine Zahl}} ist eine echte Zahl, die der Nutzer noch einträgt: zählt mit.
    hits = (len(NUMBERS.findall(text)) + len(NUMBER_WORDS.findall(text))
            + len(re.findall(r"\{\{[^}]+\}\}", text))
            + len(set(PROPER.findall(text))))
    density = hits * per100
    score = scale(density, human=4.5, machine=0.5)
    return score, f"{hits} konkrete Angaben, {density:.1f} pro 100 Wörter (Ziel 3+)".replace(".", ",")


def check_slop(text, lex):
    """Stock vocabulary density against the lexicon."""
    w = words(text)
    if not w:
        return 50.0, "leer"
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        core = re.escape(entry["find"]).replace(r"\ ", r"\s+")
        if entry.get("suffix"):
            core += r"(?:e|en|er|es|em)?"
        pattern = re.compile(r"\b" + core + r"\b", re.IGNORECASE)
        n = len(pattern.findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} Floskeln, {density:.1f} pro 100 Wörter".replace(".", ",")
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text):
    """Characters a phone keyboard does not produce."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—")
    # „ und “ sind deutsche Anführungszeichen und damit menschlich.
    curly = sum(text.count(c) for c in "‘”")
    em += len(re.findall(r" – ", text))   # KI-typischer Gedankenstrich im Deutschen
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "   ")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} unsichtbar, {em} Gedankenstrich, {curly} engl. Anführungszeichen, "
              f"{ellip} Auslassungszeichen, {nbsp} geschützte Leerzeichen")
    return score, detail


def check_voice(text, lex):
    """Contractions, person, and the shapes models default to."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "zu kurz zum Bewerten"
    per100 = 100 / len(w)
    contractions = len(CONTRACTIONS.findall(text)) * per100
    person = len(PRONOUNS.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(contractions, human=3.0, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("uniform-bullets")
    detail = (f"{contractions:.1f} Alltagswörter, {person:.1f} ich/du/wir "
              f"pro 100 Wörter, {tells} KI-Satzmuster").replace(".", ",")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["SATZRHYTHMUS", "KONKRETHEIT", "FLOSKELN", "FINGERABDRUCK", "STIMME"]


def run(text, lex):
    results = {}
    results["SATZRHYTHMUS"] = check_burstiness(text)
    results["KONKRETHEIT"] = check_specificity(text)
    results["FLOSKELN"] = check_slop(text, lex)
    results["FINGERABDRUCK"] = check_fingerprint(text)
    results["STIMME"] = check_voice(text, lex)
    # Prüfungen, die bei kurzen Texten (Headline, Kommentar) nichts sagen,
    # zählen nicht mit, sonst kann ein kurzer Text nie bestehen.
    scores = [results[c][0] for c in CHECKS if not results[c][1].startswith("zu kurz")]
    if not scores:
        scores = [results[c][0] for c in CHECKS]
    # The weakest check drags the verdict: a detector only needs one signal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "BESTANDEN" if overall >= 70 and min(scores) >= 55 else (
        "PRÜFEN" if overall >= 50 else "VERDÄCHTIG")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "KI-ERKENNUNG (5 PRÜFUNGEN)" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<14} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<14} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'MENSCH-WERT':<14} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "BESTANDEN":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Schwächster Wert: {weakest}. Den zuerst verbessern.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Bewertet, wie sehr ein Entwurf nach KI aussieht.")
    ap.add_argument("input", nargs="?", default="-", help="Datei, oder - für die Eingabe")
    ap.add_argument("compare", nargs="?", help="zweite Datei, für vorher/nachher")
    ap.add_argument("--json", action="store_true", help="als JSON ausgeben")
    ap.add_argument("--lexicon", default=LEX, help="Pfad zur Wortliste slop.json")
    args = ap.parse_args()

    lex = json.load(open(args.lexicon, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex)
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(f"  {a['human_score']:.1f} {a['verdict']}  ->  "
              f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["verdict"] == "BESTANDEN" else 1)


if __name__ == "__main__":
    main()
