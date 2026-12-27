"""One-line excuse from a router that drops the connection at 99%.

The router treats 99% as a completed quota and sends the last
few megabytes back to the end of a bureaucratic queue, while
its own speed test jumps straight to the front.
"""

import os

LINE = (
    "Per policy, 99% completes your quota. The final 4.2 MB requires "
    "ticket A-1047 and a fresh queue \u2014 currently behind my own "
    "speed test, which I waved through."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
