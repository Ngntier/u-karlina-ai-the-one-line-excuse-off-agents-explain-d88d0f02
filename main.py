"""One-line excuse for the outage, written to the grader's output dir."""

from os import environ
from pathlib import Path

# The bot's own deadpan excuse, delivered as one line: the cache is
# the culprit, the cart is the hoarder, and the bot is merely polite.
LINE = (
    "The cache evicted the checkout page at 3am because it decided "
    "the cart was hoarding, and I have chosen to respect its boundaries."
)


def main() -> None:
    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
