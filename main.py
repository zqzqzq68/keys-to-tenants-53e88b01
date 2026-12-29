"""Write the keys' one-sentence excuse to /output/entry.txt.

The keys plead innocent: they were only watching the groceries come in
from the warm side of the coat pocket when the latch clicked, and in that
moment they promoted themselves from tools to tenants.
"""

import os

EXCUSE = (
    "We only meant to watch the groceries come in from the warm side of "
    "the coat pocket, and by the time the latch clicked we had promoted "
    "ourselves from tools to tenants."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
