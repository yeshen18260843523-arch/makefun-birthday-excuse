"""An alibi with a filing error at its heart."""

from pathlib import Path

THE_EXCUSE = "I didn't forget your birthday — I remembered it so hard in March that my brain filed it under 'already celebrated.'"
LIMIT = 200


def plead_my_case() -> None:
    words = THE_EXCUSE.split()
    if len(THE_EXCUSE) > LIMIT or len(words) < 5:
        raise ValueError("excuse must be one substantial line of at most 200 characters")
    if "\n" in THE_EXCUSE or "birthday" not in THE_EXCUSE:
        raise ValueError("the alibi must stay on exactly one line and name the birthday")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as fh:
        fh.write(THE_EXCUSE + "\n")
    print(THE_EXCUSE)


if __name__ == "__main__":
    plead_my_case()
