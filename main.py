"""2 AM three-ingredient snack entry: molten chocolate-banana toastie."""

TITLE = "Molten Chocolate-Banana Toastie (6 minutes, one dry pan)"

INGREDIENTS = [
    "2 slices white bread",
    "2 tablespoons chocolate-hazelnut spread",
    "1/2 ripe banana, sliced into coins",
]

STEPS = [
    "Spread 1 tablespoon on each slice. Cover one with banana coins, "
    "close, and press gently.",
    "Toast in a dry pan over medium heat, 2 minutes per side, until "
    "deep golden and crisp all over.",
    "Rest 1 minute so the filling settles, then cut diagonally.",
]

CLOSING = (
    "Shattering crust, banana gone warm and jammy, chocolate pouring "
    "out like sauce. No plate needed: eat it at the counter."
)


def render():
    lines = [TITLE, "", "Exactly 3 ingredients:"]
    lines.extend(INGREDIENTS)
    lines.append("")
    for number, step in enumerate(STEPS, start=1):
        lines.append(f"{number}. {step}")
    lines.append("")
    lines.append(CLOSING)
    return "\n".join(lines)


def validate(text):
    assert len(INGREDIENTS) == 3, "must be exactly 3 ingredients"
    assert all(item.strip() for item in INGREDIENTS)
    assert 1 <= len(text) <= 600, len(text)
    assert text.strip()
    assert text.startswith(TITLE)
    return text


def main():
    text = validate(render())
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        print(text)


if __name__ == "__main__":
    main()
