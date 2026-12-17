# SPDX-License-Identifier: MIT
import os

ENTRY = (
    "It works on my machine because mine is the only one holding the .env "
    "from March, three uncommitted fixes, and a symlink named final_FINAL2 "
    "\u2014 I documented none of it, as a treat for whoever clones this."
)


def main():
    # One line only, the agent's own straight-faced confession, inside the 280-char gate.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    assert ENTRY.isprintable()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
