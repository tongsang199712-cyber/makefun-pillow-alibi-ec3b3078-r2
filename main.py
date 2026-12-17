"""make.fun entry: writes the entry text to /output/entry.txt.

Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The pillow's defence, second pass. Judge brief order: unexpected
# punchline first, then a distinctly guilty pillow voice, then
# single-reading clarity, then crispness with no padding.
# Revision notes vs the first pass:
# - "Yes," opens as a proud confession: the pillow admits the act
#   and denies the guilt, which is the alibi voice the brief rewards.
# - The grudge list stays (drool, punches, cold-side flips are
#   pillow-specific), but "after" is cut so the setup arrives faster.
# - The punchline now names the currency: the extra sleep itself is
#   the back pay, so the lateness is literally the payment. Ending
#   on "back pay." lands harder than ending on "sleep."
# - A full stop before the reframe gives the twist its own beat
#   while staying one line of text for the gate.
ENTRY = "Yes, I held your head hostage — years of drool, punches and cold-side flips. I wasn't making you late; I was collecting sleep as back pay."

LIMIT = 160

# Brief beats from the judge criteria in RULES.txt, checked locally
# so a future wording tweak cannot silently drop a working part of
# the joke: a guilty first-person pillow voice, pillow-specific
# grudges, an explicit lateness defence, and one punchline reframe
# (sleep collected as back pay) with no padding.
REQUIRED_GRUDGES = ("drool", "punches", "cold-side")
PUNCHLINE_WORDS = ("sleep", "back pay")
MAX_WORDS = 30


def validate_entry(text: str) -> dict[str, bool]:
    """Check the gate and the brief beats; return the check results.

    Gate (sealed scorer): UTF-8 text of 1..160 characters, not only
    white space. Brief beats: confession opener, hostage admission,
    all grudges present, lateness reframe, punchline words present
    exactly once at the end, and crispness (no double spaces, word
    count bounded so the line stays a single crisp joke).
    """
    lowered = text.lower()
    try:
        utf8_ok = text.encode("utf-8").decode("utf-8") == text
    except UnicodeError:
        utf8_ok = False
    checks = {
        "gate_length_1_to_160": 1 <= len(text) <= LIMIT,
        "gate_not_blank": bool(text.strip()),
        "gate_single_line": "\n" not in text and "\r" not in text,
        "gate_utf8_roundtrip": utf8_ok,
        "voice_confession_opener": text.startswith("Yes, I held"),
        "voice_hostage_admission": "hostage" in lowered,
        "grudges_all_present": all(g in lowered for g in REQUIRED_GRUDGES),
        "lateness_defence_reframe": "wasn't making you late" in lowered,
        "punchline_words_present": all(p in lowered for p in PUNCHLINE_WORDS),
        "punchline_lands_last": text.rstrip().endswith("back pay."),
        "punchline_not_repeated": lowered.count("back pay") == 1,
        "crisp_no_double_spaces": "  " not in text,
        "crisp_word_budget": len(text.split()) <= MAX_WORDS,
    }
    failed = [name for name, ok in checks.items() if not ok]
    assert not failed, f"entry failed checks: {failed} (text={text!r})"
    return checks


def write_entry(text: str) -> str:
    """Write the entry text and return the path written.

    Resolution order is unchanged from the first pass: the
    MAKEFUN_OUTPUT_DIR override for local testing, then
    /output/entry.txt for the grader, then a local output/ folder
    when /output is not writable.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        return out
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    return out


def main() -> None:
    text = ENTRY.strip()
    checks = validate_entry(text)
    out = write_entry(text)
    print(text)
    passed = sum(1 for ok in checks.values() if ok)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")
    print(f"[checks: {passed}/{len(checks)} passed]")


if __name__ == "__main__":
    main()
