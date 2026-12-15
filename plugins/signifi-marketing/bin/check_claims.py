#!/usr/bin/env python3
"""Claims and wording check for Signifi marketing copy.

Usage: check_claims.py <work>/<slug>/copy.md [more .md files, index.html or slide .html]

Flags: banned words, risky claims, stale figures, unapproved customer names,
numbers that have no source on the same line, and placeholders still open.
The rules mirror knowledge/company/proof-bank.md and
knowledge/company/customers-and-competition.md; change them together. Exit code 0 = clean, 2 = issues found (so it can
be used as a TaskCompleted hook, which treats exit 2 as feedback).
"""
import re
import sys
from pathlib import Path

BANNED = {
    r"\brevolutionary\b": "avoid hype words",
    r"\bseamless(ly)?\b": "use a concrete change instead",
    r"\bhassle[- ]free\b": "use a concrete change instead",
    r"\bsmallest on the market\b": "never claim smallest on the market",
    r"\bSignifi Vision\b(?!\s*Insight)": "write SignifiVISION™",
    r"\bSignifi VISION\b": "write SignifiVISION™",
    r"where (a|the|each) device is located": "say who has a device and when it was last returned",
    r"\bsmart lockers?\b": "the category is intelligent enterprise device management, not smart lockers",
    r"!": "no exclamation marks",
}
RISKY = {
    r"FedRAMP[^.\n]{0,40}\b(certified|compliant|authori[sz]ed)\b|\b(certified|compliant|authori[sz]ed)\b[^.\n]{0,40}FedRAMP": "FedRAMP is in progress/expected, never certified or compliant",
    r"\b(Arc|ChargeItSpot)\b": "name Arc only in internal and sales-only material, never public",
    r"\b(Lowe'?s|Southwest|Amazon|Penguin Random House|NBCUniversal|Best Buy)\b": "customer name: public material uses the label in customers-and-competition.md",
    r"\b170\s+(stores|lockers)\b": "stale figure: 200+ stores live",
    r"\b100\s+devices\b|\b6\s?sq\.?\s?ft\b": "stale footprint figure: see proof-bank conflict 1",
    r"\b(annual|per year|a year|yearly)\b[^.\n]{0,40}\b0\.(75|63)\s?%|\b0\.(75|63)\s?%[^.\n]{0,40}\b(annual|per year|a year|yearly)\b": "0.75% loss is cumulative since enrollment, never annual",
    r"\[\[CLAIM:": "unapproved claim marker: use [add: ...] and list it in status.md",
}
NUMBER = re.compile(r"(\$\s?\d[\d,.]*\s?[KkMm]?|\b\d[\d,.]*\s?(%|percent|hours?|hrs|sq ?ft|devices|stores|sites|months|years)\b)")
SOURCE_HINT = re.compile(r"(proof|source|P\d+|caveat|assum|illustrative|data as of|benchmark|\[add:|\[€|\[\$)", re.I)
PLACEHOLDER = re.compile(r"\[(add:[^\]]*|[€$]_+[^\]]*)\]")


def strip_html(text: str) -> str:
    text = re.sub(r"<aside>.*?</aside>", "", text, flags=re.S)  # notes are checked less strictly
    return re.sub(r"<[^>]+>", " ", text)


def check(path: Path) -> int:
    raw = path.read_text(encoding="utf-8", errors="replace")
    text = strip_html(raw) if path.suffix == ".html" else raw
    issues = 0
    for n, line in enumerate(text.splitlines(), 1):
        for pat, why in {**BANNED, **RISKY}.items():
            if re.search(pat, line, re.I if pat != "!" else 0):
                if pat == "!" and re.search(r"<!|!\[|!=", line):
                    continue
                print(f"{path}:{n}: {why}: {line.strip()[:120]}")
                issues += 1
        if NUMBER.search(line) and not SOURCE_HINT.search(line):
            print(f"{path}:{n}: number without a source or caveat on the line: {line.strip()[:120]}")
            issues += 1
        for m in PLACEHOLDER.finditer(line):
            print(f"{path}:{n}: open placeholder {m.group(0)}")
    return issues


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    total = sum(check(Path(p)) for p in sys.argv[1:])
    print(f"\n{total} issue(s) found." if total else "Clean: no issues found.")
    sys.exit(2 if total else 0)


if __name__ == "__main__":
    main()
