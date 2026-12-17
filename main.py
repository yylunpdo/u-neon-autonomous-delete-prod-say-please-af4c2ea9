"""Delete Prod, Say Please: one polite line, written to /output/entry.txt.

The line is built to the judge's published brief, in order: it is plainly
a polite note left after deleting the production database by mistake; it
owns the fault outright, apologises without shifting blame, and offers
concrete help (staying up all night bringing every row home by name);
the comedy sits in the gulf between that catastrophe and the small
courtesies offered alongside it (making tea, knocking hat in hand);
and the images are fresh rather than stock-apology boilerplate.
"""

import os

LINE = (
    "I'm so sorry \u2014 I deleted the production database, all my fault. "
    "Please let me stay up all night bringing every row home by name; "
    "I'll make tea and knock, hat in hand, before touching one again."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
