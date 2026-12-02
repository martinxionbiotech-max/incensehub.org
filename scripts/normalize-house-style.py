#!/usr/bin/env python3
"""Normalize English content to IncenseHub's British-English house style.

Only Markdown content is changed. Code fences, inline code, URLs and HTML tags
are protected so a spelling pass cannot break markup or links.
"""
from pathlib import Path
import re
import sys

ROOT = Path("src/content")

PAIRS = {
    "organize": "organise",
    "organized": "organised",
    "organizing": "organising",
    "organization": "organisation",
    "organizations": "organisations",
    "color": "colour",
    "colors": "colours",
    "colored": "coloured",
    "coloring": "colouring",
    "behavior": "behaviour",
    "behaviors": "behaviours",
    "behavioral": "behavioural",
    "center": "centre",
    "centers": "centres",
    "centered": "centred",
    "centering": "centring",
    "analyze": "analyse",
    "analyzed": "analysed",
    "analyzing": "analysing",
    "fiber": "fibre",
    "fibers": "fibres",
    "labor": "labour",
    "labors": "labours",
    "defense": "defence",
    "defenses": "defences",
    "catalog": "catalogue",
    "catalogs": "catalogues",
    "gray": "grey",
    "mold": "mould",
    "molds": "moulds",
    "molded": "moulded",
    "molding": "moulding",
    "favor": "favour",
    "favors": "favours",
    "favored": "favoured",
    "favorite": "favourite",
    "favorites": "favourites",
    "traveling": "travelling",
    "traveled": "travelled",
    "traveler": "traveller",
    "travelers": "travellers",
    "canceled": "cancelled",
    "canceling": "cancelling",
    "fueled": "fuelled",
    "fueling": "fuelling",
    "smolder": "smoulder",
    "smoldering": "smouldering",
    "artifact": "artefact",
    "artifacts": "artefacts",
    "skeptic": "sceptic",
    "skeptical": "sceptical",
    "skepticism": "scepticism",
    "acknowledgment": "acknowledgement",
    "acknowledgments": "acknowledgements",
    "aging": "ageing",
    "modeling": "modelling",
    "modeled": "modelled",
    "labeling": "labelling",
    "labeled": "labelled",
    "offense": "offence",
    "offenses": "offences",
    "plow": "plough",
    "plows": "ploughs",
    "jewelry": "jewellery",
}

PROTECT = [
    re.compile(r"```[\s\S]*?```"),
    re.compile(r"`[^`]*`"),
    re.compile(r"https?://\S+"),
    re.compile(r"<[^>]+>"),
]

def protect(text):
    saved = []
    def repl(m):
        saved.append(m.group(0))
        return f"\x00{len(saved)-1}\x00"
    for pat in PROTECT:
        text = pat.sub(repl, text)
    return text, saved

def restore(text, saved):
    for i, value in enumerate(saved):
        text = text.replace(f"\x00{i}\x00", value)
    return text

def replacement(m):
    word = m.group(0)
    uk = PAIRS[word.lower()]
    if word.isupper():
        return uk.upper()
    if word[0].isupper():
        return uk[0].upper() + uk[1:]
    return uk

pattern = re.compile(r"\b(?:" + "|".join(re.escape(k) for k in sorted(PAIRS, key=len, reverse=True)) + r")\b", re.I)

total = 0
changed_files = 0
for path in sorted(ROOT.rglob("*.md")):
    original = path.read_text()
    text, saved = protect(original)
    text, n = pattern.subn(replacement, text)
    text = restore(text, saved)
    if n:
        path.write_text(text)
        total += n
        changed_files += 1
        print(f"{path}: {n}")

print(f"\n{total} replacements in {changed_files} files", file=sys.stderr)
