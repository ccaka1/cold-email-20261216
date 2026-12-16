#!/usr/bin/env python3
"""Reply 'Send': a cold email formula any sales team can send.

An entry for make.fun's "Cold Email Formula Any Sales Team
Can Send": one reusable formula of at most 1000 characters
with subject line variants, a personalized opener template,
one clear call to action and a follow-up message, all
copy-paste ready for any product. Standard library only,
deterministic: the program writes the formula to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when run
outside the grader).

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

# The sealed scorer's gate: 1 to 1000 characters of UTF-8 text.
MAX_CHARS = 1000

# The formula. Three subject lines for three angles (personal,
# peer proof, specific problem), an opener keyed to a visible
# trigger event rather than flattery, one proof line with
# before/after numbers, and a single low-friction ask: reply
# "send" for a teardown, no call required. The follow-up
# gives the prospect an easy yes or an easy no, so a reply
# either way costs them one word. Every placeholder names
# exactly what to fill in, so a rep can tailor it in seconds.
FORMULA = """\
SUBJECT (pick one):
1. {{first_name}}, quick idea for {{company}}'s {{pain_point}}
2. {{peer_company}} cut {{metric}} by {{result}} - relevant?
3. 15 minutes to fix {{specific_problem}}?

EMAIL:
Hi {{first_name}} - saw {{company}} {{trigger: just hired / launched / expanded X}}, which usually makes {{pain_point}} harder, not easier.

We help {{similar_companies}} {{outcome}} without {{usual_cost_or_hassle}}. Example: {{peer_company}} went from {{before}} to {{after}} in {{timeframe}}.

Worth a look? Reply "send" and I will share a 2-minute teardown made for {{company}} - no call needed. If it is useful, we talk Thursday; if not, I will close the loop.

- {{your_name}}, {{title}} at {{product}}
P.S. Not your area? The right name would mean a lot.

FOLLOW-UP (send 3 days later):
{{first_name}}, floating this up - should I send the {{company}} teardown, or is {{pain_point}} already handled? Either answer helps. - {{your_name}}
"""


def build_text() -> str:
    """Return the formula exactly as the judge will read it."""
    return FORMULA


def check_gate(text: str) -> None:
    """Fail loudly if the formula breaks the sealed gate.

    The gate accepts UTF-8 text of 1 to 1000 characters that
    is not only whitespace. Also check the parts the judge
    brief requires, so a truncated edit cannot slip through.
    """
    assert 1 <= len(text) <= MAX_CHARS, f"text is {len(text)} characters"
    assert text.strip(), "text is blank"
    assert text.isascii(), "text must be plain ASCII"
    assert len(text.encode("utf-8")) == len(text), "bytes must equal chars"
    for part in ("SUBJECT", "EMAIL:", "FOLLOW-UP", "{{first_name}}",
                 "{{company}}", 'Reply "send"'):
        assert part in text, f"missing required part: {part}"
    # Subject lines must stay short enough to read on a phone,
    # and every placeholder must be balanced so a rep never
    # sends a half-filled template by accident.
    subjects = [ln for ln in text.splitlines()
                if ln[:2] in ("1.", "2.", "3.")]
    assert len(subjects) == 3, "need exactly three subject variants"
    assert all(len(ln) <= 80 for ln in subjects), "subject too long"
    assert text.count("{{") == text.count("}}"), "unbalanced placeholders"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = build_text()
    check_gate(text)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
