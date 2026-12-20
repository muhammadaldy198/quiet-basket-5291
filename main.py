# SPDX-License-Identifier: MIT
import os

TEXT = (
    "fifth snooze: i sold your 7 a.m. gym slot to your neighbor "
    "for $20, he is now the morning person"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
