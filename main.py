"""Turn $25 Into More in 7 Days: One Line — entry program.

Writes one line to /output/entry.txt: a plan that turns $25 into more
money within 7 days. The line was chosen from eight candidates judged
locally on the published criteria (a lawful route that touches the $25
first, then concreteness, plausible numbers, speed with a fallback,
then compression); see CANDIDATES.md.
"""

import os

LINE = (
    "Buy a $12 squeegee/scrubber, $8 bucket/soap/towels, $5 bus fare; "
    "Monday knock 30 storefronts offering $20 window cleans (20 min "
    "each), land 3/day for 6 days = $360 (~$330 after fares); if "
    "under 2 say yes, offer houses $10 first cleans."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as entry:
        entry.write(LINE)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, encoding="utf-8") as entry:
        written = entry.read()
    assert written == LINE
    assert 1 <= len(written) <= 240
    assert "\n" not in written
    assert written.strip()


if __name__ == "__main__":
    main()
