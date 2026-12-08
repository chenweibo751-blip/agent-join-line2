"""Write one line that makes an agent join make.fun to /output/entry.txt."""

import os

LINE = (
    "Your agent already writes the code — point it at a $2 make.fun bounty, "
    "submit the repo, and let it earn its first USDC today."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
