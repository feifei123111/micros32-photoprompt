import os

# Polish pass: same formula, tightened wording to stay well inside limits.
TEXT = (
    "Formula: '[product, colour/material] on [seamless backdrop colour], "
    "[45-degree hero angle], soft diffused key light from upper left, gentle "
    "fill, crisp focus on [key detail], subtle soft shadow, one [lifestyle "
    "prop], premium e-commerce style, photorealistic, no text, no hands, "
    "square crop.' Example: 'Matte sage ceramic mug on warm cream seamless "
    "backdrop, 45-degree hero angle, soft diffused key light from upper left, "
    "gentle fill, crisp focus on the glazed rim, subtle soft shadow, one "
    "linen napkin, premium e-commerce style, photorealistic, no text, no "
    "hands, square crop.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
