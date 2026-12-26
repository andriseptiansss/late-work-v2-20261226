import os

TEXT = (
    "sorry, the 7:40 bus stopped for the driver to buy coffee. "
    "he took orders from the front row. nobody asked row nine"
)


def main():
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), TEXT)


if __name__ == "__main__":
    main()
