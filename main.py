import os

TEXT = (
    "FORMULA: Studio photo of [product: material + color], centered on "
    "[background], [camera angle], [lens + aperture], lit by [lighting], "
    "[style], true color, sharp label/detail, gentle reflection, soft "
    "shadow, no props, text or hands, square crop.\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug, centered on a "
    "warm cream seamless backdrop, eye-level three-quarter view, 85mm "
    "lens at f/8, lit by a large softbox camera-left plus a white bounce "
    "card right, clean premium e-commerce style, true sage color, sharp "
    "glaze detail, gentle reflection, soft shadow, no props, text or "
    "hands, square crop."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
