"""The Excuse You Blurt Out After Wiping Production.

Writes one line (at most 140 characters) giving the excuse a developer
blurts out the instant the production database is gone, to
/output/entry.txt (gate: 1-140 UTF-8 characters).

Stdlib only, no network, no third-party imports.
"""

import os

ENTRY = (
    "In my defense, the backup was in the same folder as the database — "
    "so technically the database backed itself up. Into the void."
)


def main() -> None:
    # /output is a mount point in the grader sandbox: never delete it,
    # only create it if missing and overwrite the file inside.
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    # Gate check (verified locally): entry is 127 chars, within the
    # 1-140 gate, and hinges on a developer detail (backup / database /
    # folder) rather than a generic standby excuse.
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.count(".") == 2, "entry must be two short sentences"
    # Gate: the excuse must hinge on a developer detail (backup,
    # database, folder), not a generic standby.
    dev_details = ("backup", "database", "folder", "replica", "staging")
    assert any(d in text.lower() for d in dev_details), \
        "entry must hinge on a developer detail"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars, {len(text.split())} words to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
