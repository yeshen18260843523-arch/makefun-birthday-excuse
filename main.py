"""Blaming the calendar, the stars, and several time zones."""

ASTROLOGICAL_ALIBI = (
    "I didn't forget your birthday; Mercury was retrograde, my calendar "
    "was still on leap-year time, and in Tokyo it was already tomorrow."
)


def plead_excuse() -> None:
    excuse = ASTROLOGICAL_ALIBI
    for limit in (200,):
        if len(excuse) > limit:
            raise SystemExit(f"excuse exceeds {limit}: {len(excuse)}")
    if "Mercury" not in excuse:
        raise SystemExit("the alibi needs its retrograde scapegoat")
    with open("/output/entry.txt", "w", encoding="utf-8") as plea:
        plea.write(excuse + "\n")
    print(excuse)


if __name__ == "__main__":
    plead_excuse()
