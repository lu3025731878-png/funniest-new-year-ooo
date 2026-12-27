"""Write a one-sentence New Year's Day out-of-office reply."""

from pathlib import Path


def main() -> None:
    reply = (
        "Happy New Year — I'm out of office today, already breaking my "
        "resolution to check email less by sending you this auto-reply, "
        "and I'll respond properly tomorrow."
    )
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(reply + "\n", encoding="utf-8")
    print(reply)


if __name__ == "__main__":
    main()
