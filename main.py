import os

LINE = (
    "A cabbage wedge, butter, white miso: char the cut side undisturbed till "
    "almost black, baste in foaming miso butter — caramel-sweet outside, silky within."
)


def main():
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(
        os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
        "w",
        encoding="utf-8",
    ) as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
