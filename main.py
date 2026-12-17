"""Just One More Dependency.

Writes one excuse (<=200 chars) to /output/entry.txt. The turn: the new
package promises to clean up the old ones, then brings its own entourage.
"""

import os

LINE = (
    "Trust me, this last dependency uninstalls the previous 300 — "
    "right after it moves its own 47 closest friends into node_modules."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
