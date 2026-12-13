"""Your game character's one-line Yelp review entry."""
import os

ENTRY = "★★☆☆☆ Would respawn again: my player hoards 400 potions, skips every cutscene, then dies to the same trap and calls it 'lag'."


def main():
    # Final entry: star rating plus one specific player habit.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
