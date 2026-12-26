"""Two stars: boundaries, purchased at $3,600, tested at 2 a.m.

A one-line review of the writer's own 2026. A year of therapy taught
boundaries at full price; the first person asked whether they were
working was the ex they were built for, texted at 2 a.m. Two stars,
not one: the boundaries exist, they just failed their first inspection.
The program writes that two-star review to /output/entry.txt.
"""

import os

LINE = (
    "★★☆☆☆ 2026: $3,600 of therapy taught me boundaries, "
    "so I texted my ex at 2 a.m. to ask if he'd noticed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
