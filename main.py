import os

RULE = (
    "Please watch popcorn closely, dear colleague: thirty seconds too long "
    "turns snack time into a fire drill nobody scheduled, butter included."
)


def main():
    # Challenger class: burnt popcorn as an unscheduled fire drill, 139 characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RULE)


if __name__ == "__main__":
    main()
