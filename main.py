#!/usr/bin/env python3
"""Write the funniest line a CAPTCHA could say to a human to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no randomness.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
200 characters, not only white space; this line is 164 characters.
"""

import os

LINE = (
    "Prove you’re human: select every image containing a meeting that could "
    "have been an email. There are none. That’s how we know — only a robot "
    "would still be looking."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
