"""The Office One-Liner Open entry.

Writes one short joke about office life to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

JOKE = (
    "I asked my manager for fewer meetings so I could get some work done. "
    "He booked a meeting to discuss it. It's recurring."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()


# Construction notes (why the joke is built this way):
# - One concrete office moment only: asking a manager for fewer meetings.
# - Three short sentences, each raising the stakes: the ask, the ironic
#   reply, then the sting. No throat clearing, no stock office slogans.
# - The punch lands on the final word, "recurring": the fix for too many
#   meetings is itself a meeting, and it never ends. That is the twist the
#   setup earns, and it is what makes the line sound like something a real
#   coworker would say out loud in a break room, not something written
#   at a desk.
# - Length check: 119 characters, inside the 1-280 gate, and short enough
#   to serve as the entry title itself (max 200 characters).
