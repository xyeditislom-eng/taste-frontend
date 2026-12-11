#!/usr/bin/env python3
"""Lint the visible words of an HTML page (or a .md draft) for generic, model-written copy.

Usage:
    python3 -I copy_check.py index.html [more.html ...] [--json]

Prints FAIL and WARN lines; exits 1 when any FAIL is found. Standard library only.
FAIL: placeholders, leftover chat text, filler words, stock phrases, dead links.
WARN: patterns that are fine once but read as generated when repeated.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

FILLER_WORDS = [
    "delve", "tapestry", "testament to", "realm", "embark", "beacon", "multifaceted", "paradigm",
    "myriad", "plethora", "meticulous", "elevate", "elevates", "unlock", "unlocks", "unleash",
    "empower", "empowers", "supercharge", "turbocharge", "seamless", "seamlessly", "effortless",
    "effortlessly", "cutting-edge", "revolutionary", "revolutionize", "transformative", "holistic",
    "next-level", "next-generation", "world-class", "best-in-class", "game-changer", "game-changing",
    "state-of-the-art", "synergy", "leverage", "reimagine", "reimagined", "robust", "nestled",
    "unparalleled", "unrivalled", "unrivaled",
    # Uzbek / Russian equivalents of the same filler
    "inqilobiy", "beqiyos", "mukammal yechim", "yangi darajaga", "kelajak shu yerda",
    "революционн", "непревзойденн", "инновационн", "бесшовн",
]
STOCK_PHRASES = [
    "in today's fast-paced world", "unlock the power of", "the future of", "say goodbye to",
    "whether you're", "join thousands of", "trusted by teams", "imagine a world where",
    "ready to transform", "look no further", "one-stop shop", "made simple", "at your fingertips",
    "in just a few clicks", "it's not just a", "not only", "here's the thing", "let that sink in",
    "where innovation meets", "take it to the next level",
]
VIRTUE_WORDS = ["honest", "genuinely", "truly", "simply", "thoughtfully", "carefully", "intentional",
                "effortless", "quietly"]
WEAK_BUTTONS = {"learn more", "read more", "discover", "explore", "more", "click here", "get started",
                "batafsil", "ko'proq", "подробнее", "узнать больше"}
DEFAULT_NAMES = ["kestrel", "halcyon", "lumen", "nimbus", "fieldnote", "brightloop", "acme",
                 "northwind", "zenith", "vertex", "priya", "amara okafor", "elara"]
RESIDUE = [r"lorem ipsum", r"\[[A-Z][^\]]{1,40}\]", r"\{\{[^}]+\}\}", r"\bTODO\b", r"certainly!",
           r"i hope this helps", r"as an ai", r"your (company|brand) name", r"\(sample\)",
           r"illustrative", r"representative image"]
PROCESS_TALK = [r"this section (shows|covers)", r"below,? you'?ll find", r"here are \d+ reasons",
                r"we'?ve added"]
DEAD_METAPHORS = [r"\bwhere \w+(?: \w+)? meets\b", r"\bin the heart of\b", r"\bthe world of\b",
                  r"\becosystem\b", r"\blandscape of\b"]
CONTRAST = [r"\bnot just\b", r"\brather than\b", r"\binstead of\b", r"\bwithout the\b", r"isn't .{1,30} it's"]
SKIP_TAGS = {"script", "style", "noscript", "template", "svg", "code", "pre"}


class PageText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.chunks: list[str] = []
        self.headings: list[str] = []
        self.buttons: list[str] = []
        self.dead_links = 0
        self.h1: list[str] = []
        self._capture: list[tuple[str, list[str]]] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("br", "img", "input", "meta", "link", "hr", "source"):
            if tag == "img" and a.get("alt"):
                self.chunks.append(a["alt"])
            return
        self.stack.append(tag)
        if tag == "a" and (a.get("href") in ("#", "", None) and "role" not in a):
            self.dead_links += 1
        if tag in ("h1", "h2", "h3") or tag == "button" or (tag == "a" and "btn" in (a.get("class") or "")):
            self._capture.append((tag, []))

    def handle_endtag(self, tag):
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass
        if self._capture and self._capture[-1][0] == tag:
            t, parts = self._capture.pop()
            text = " ".join(" ".join(parts).split())
            if not text:
                return
            if t in ("h1", "h2", "h3"):
                self.headings.append(text)
                if t == "h1":
                    self.h1.append(text)
            else:
                self.buttons.append(text)

    def handle_data(self, data):
        if any(t in SKIP_TAGS for t in self.stack):
            return
        self.chunks.append(data)
        for _, parts in self._capture:
            parts.append(data)


def find_all(patterns, text):
    hits = []
    for p in patterns:
        hits += [m.group(0) for m in re.finditer(p, text, flags=re.IGNORECASE)]
    return hits


def check(path: Path) -> list[tuple[str, str, str]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    findings: list[tuple[str, str, str]] = []
    add = lambda level, rule, msg: findings.append((level, rule, msg))

    if path.suffix.lower() in (".md", ".txt"):
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", raw)  # markdown links are not placeholders
        text = re.sub(r"```.*?```|`[^`]*`", " ", text, flags=re.DOTALL)  # skip code
        headings = [l.lstrip("# ").strip() for l in raw.splitlines() if l.startswith("#")]
        buttons, h1, dead = [], headings[:1], 0
    else:
        p = PageText()
        p.feed(raw)
        text = " ".join(" ".join(p.chunks).split())
        headings, buttons, h1, dead = p.headings, p.buttons, p.h1, p.dead_links
        if "<html" in raw.lower() and not re.search(r"<html[^>]*\blang=", raw, re.IGNORECASE):
            add("FAIL", "lang", "<html> has no lang attribute")
    low = text.lower()

    for hit in find_all(RESIDUE, text):
        add("FAIL", "residue", f"placeholder or leftover text: {hit!r}")
    for w in FILLER_WORDS:
        n = len(re.findall(rf"(?<![\w-]){re.escape(w)}", low))
        if n:
            add("FAIL", "filler-word", f"{w!r} x{n}: replace it with the fact it stands for")
    for s in STOCK_PHRASES:
        if s in low:
            add("FAIL", "stock-phrase", f"{s!r}")
    for hit in find_all(PROCESS_TALK, text):
        add("FAIL", "process-talk", f"the page talks about itself: {hit!r}")
    for hit in find_all(DEAD_METAPHORS, text):
        add("FAIL", "dead-metaphor", f"{hit!r}: name the street or the thing instead")
    if dead:
        add("FAIL", "dead-link", f"{dead} link(s) to '#' or an empty href")

    for b in buttons:
        if b.lower().strip(" →›>") in WEAK_BUTTONS:
            add("FAIL", "weak-button", f"button {b!r}: use a verb plus what the visitor gets")
    if len(set(b.lower() for b in buttons)) > 10:
        add("WARN", "button-count", f"{len(set(buttons))} different button labels (keep it to 10 or fewer)")

    if len(h1) != 1 and path.suffix.lower() not in (".md", ".txt"):
        add("WARN", "h1-count", f"{len(h1)} h1 elements (expected exactly one)")
    for h in h1:
        n = len(h.split())
        if n > 10:
            add("WARN", "h1-length", f"h1 has {n} words; name the category in 2 to 8: {h!r}")
        if h.endswith("?") or h.endswith("!"):
            add("FAIL", "h1-shape", f"h1 is a question or exclamation: {h!r}")
    for h in headings:
        if h.endswith("?") and len(h.split()) > 3:
            add("WARN", "question-heading", f"question as a heading: {h!r} (fine only in an FAQ)")
        if ":" in h:
            add("WARN", "colon-heading", f"colon heading: {h!r}")
    two_frag = [h for h in headings if re.fullmatch(r"[^.]{2,40}\.\s+[^.]{2,40}\.", h)]
    if len(two_frag) > 1:
        add("WARN", "two-fragment", f"{len(two_frag)} 'X. Y.' headings (once per page at most): {two_frag[:3]}")
    caps = [h for h in headings if len(h) > 3 and h.isupper()]
    if caps:
        add("WARN", "all-caps", f"all-caps headings: {caps[:3]}")

    n = len(find_all(CONTRAST, text))
    if n > 2:
        add("WARN", "contrast-frame", f"{n} 'not X but Y / rather than / instead of' frames (2 at most)")
    virtue = [w for w in VIRTUE_WORDS if re.search(rf"\b{w}\b", low)]
    if virtue:
        add("WARN", "virtue-word", f"virtue words describing the client: {virtue}")
    for name in DEFAULT_NAMES:
        if re.search(rf"\b{name}\b", low):
            add("WARN", "default-name", f"{name!r} is a name models keep coining; use the brief's names")
    ex = text.count("!")
    if ex:
        add("WARN", "exclamation", f"{ex} exclamation mark(s)")
    dashes = text.count("—")
    if dashes > 3:
        add("WARN", "em-dash", f"{dashes} em dashes; vary punctuation")
    stats = re.findall(r"\b\d+(?:[.,]\d+)?\s?(?:x|%|\+|k\+|m\+)(?=\s|$)", text, flags=re.IGNORECASE)
    if len(stats) >= 3:
        add("WARN", "proof-figures", f"{len(stats)} marketing-style figures ({stats[:4]}): only use figures from the brief")
    ing = re.findall(r",\s+(ensuring|making|allowing|enabling|helping)\b", low)
    if ing:
        add("WARN", "ing-rider", f"{len(ing)} trailing ', ensuring/making ...' clause(s)")
    years = [int(y) for y in re.findall(r"©\s*(\d{4})", text)]
    if years and max(years) < date.today().year:
        add("WARN", "stale-year", f"copyright year {max(years)} is not the current year")
    words = len(re.findall(r"\w+", text))
    if words > 1100:
        add("WARN", "word-count", f"{words} words on the page; aim for about 900")
    return findings


def main(argv: list[str]) -> int:
    as_json = "--json" in argv
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    report, failed = {}, False
    for f in files:
        if not f.is_file():
            print(f"{f}: not found", file=sys.stderr)
            failed = True
            continue
        res = check(f)
        report[str(f)] = [{"level": l, "rule": r, "message": m} for l, r, m in res]
        failed |= any(l == "FAIL" for l, _, _ in res)
        if not as_json:
            print(f"== {f}")
            for l, r, m in sorted(res, key=lambda x: x[0] != "FAIL"):
                print(f"{l:4} [{r}] {m}")
            fails = sum(1 for x in res if x[0] == "FAIL")
            print(f"-- {fails} FAIL, {len(res) - fails} WARN" if res else "-- clean")
    if as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
