"""Write the 2 AM kettle corn entry to the harness output file."""

from pathlib import Path


RECIPE_LINES = (
    "One-Pot Kettle Corn, No Bowl",
    "Ingredients (exactly 3): 1/3 cup popcorn kernels; "
    "2 tablespoons salted butter; 2 tablespoons sugar.",
    "Melt the butter and sugar in a lidded pot over medium-low heat, "
    "about 1 minute. Add the kernels, cover, and shake the pot every "
    "20 seconds for 3 minutes, until pops slow to 2 seconds apart. "
    "Rest 30 seconds, then eat straight from the pot: warm, glossy, "
    "sweet-salty popcorn with a shattering crunch, and only one pot "
    "to rinse before bed.",
)


def build_entry() -> str:
    text = "\n".join(RECIPE_LINES) + "\n"
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry length {len(text)} outside 1..600 gate")
    return text


def main() -> None:
    entry = build_entry()
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(entry, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(entry, encoding="utf-8")
    print(entry, end="")


if __name__ == "__main__":
    main()
