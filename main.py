"""One-line Yelp review of an owner, written by his tired wallet."""

import os

LINE = (
    "★☆☆☆☆ Bu Tini's warung notebook knows him better than I do: "
    "14 Indomie, 6 coffees, 'pay later' since March. Strangers get "
    "his cash tips; she gets apologies, I get receipt crumbs."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
