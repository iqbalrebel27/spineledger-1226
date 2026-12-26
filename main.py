"""SpineLedger — writes entry.txt verbatim (stdlib only, no links/keys)."""
import os

ENTRY = """SpineLedger. Sold to: Second-hand bookshops with no stock list. Price: First shelf free, then $29/month, cancel anytime.
The page: SpineLedger / Photograph one shelf. Get back a searchable, priced list of every book on it. / First shelf free, then $29/month, cancel anytime / For second-hand…
The Visitor, 74 out of 100: Your price line is clear, but I never learn what comes back for the $29 until the page runs out. Say what a month of shelves gets me.
The page now: SpineLedger / Photograph one shelf. Get back a searchable, priced list of every book on it. / First shelf free, then $29/month for up to 40 shelf lists a month, cancel anytime / For second-hand bookshops whose stock lives on shelves, not in a spreadsheet. A month gets you up to 40 shelf lists, each returned as a searchable table you can paste into your own system. / [a drawing] / You give: one straight-on…
The Visitor, 86 out of 100, it stays: Up to 40 lists for $29, and I see the table before I pay. Good enough to forward."""


def output_dir():
    # Prefer the judge-provided directory; fall back gracefully.
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output"):
        return "/output"
    if os.path.isdir("output"):
        return "output"
    return "."


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    d = output_dir()
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
