import os

ENTRY = (
    "Slide one fried egg onto garlic-rubbed toast, shower it with Parmesan, "
    "lemon zest and chili flakes; at 8:02 Kenji took one bite and traded me his bacon for a second."
)


# Construction notes (egg-breakfast):
# - Candidates drafted (5): chili-crisp fried egg, miso butter scramble,
#   Parmesan lemon toast, soy-cured yolk, herb oil poach. Pairwise against
#   the brief (one egg, one smart topping/technique, vivid and practical,
#   at most 180 chars per the sponsor brief; gate allows 199) the toast
#   won: one technique (garlic-rubbed toast) plus one shower of toppings.
# - Witnessed event, not a premise: Kenji's bacon trade is the proof, and
#   the hinge is "traded" — his breakfast becomes the price of a second.
MAX_CHARS = 180


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
