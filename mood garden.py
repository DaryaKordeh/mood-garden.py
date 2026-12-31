
"""Mood Garden: every day you log becomes a plant in your terminal garden."""

from datetime import date
from pathlib import Path

import pandas as pd

DATA_FILE = Path(__file__).with_name("garden.csv")
COLUMNS = ["date", "mood", "note"]

# mood score -> (name, plant)
MOODS = {
    1: ("rough", "🥀"),
    2: ("meh", "🌱"),
    3: ("okay", "🌿"),
    4: ("good", "🌷"),
    5: ("amazing", "🌸"),
}


def load_garden():
    if DATA_FILE.exists():
        return pd.read_csv(DATA_FILE, keep_default_na=False)
    return pd.DataFrame(columns=COLUMNS)


def save_garden(garden):
    garden.to_csv(DATA_FILE, index=False)


def ask_mood():
    print("\nHow was your day?")
    for score, (name, plant) in MOODS.items():
        print(f"  {score}. {plant} {name}")

    while True:
        choice = input("Pick 1-5: ").strip()
        if choice in ("1", "2", "3", "4", "5"):
            return int(choice)
        print("Just a number from 1 to 5, please.")


def plant_today(garden):
    today = date.today().isoformat()
    mood = ask_mood()
    note = input("One line about today (optional): ").strip()

    # one plant per day: logging again replaces today's entry
    garden = garden[garden["date"] != today]
    new_row = pd.DataFrame([[today, mood, note]], columns=COLUMNS)
    garden = new_row if garden.empty else pd.concat([garden, new_row], ignore_index=True)

    save_garden(garden)
    print(f"\nPlanted! {MOODS[mood][1]}")
    return garden


def show_garden(garden):
    if garden.empty:
        print("\nYour garden is empty. Plant your first day!")
        return

    plants = [MOODS[int(mood)][1] for mood in garden["mood"]]
    print("\n--- Your Garden ---")
    for start in range(0, len(plants), 7):
        print(" ".join(plants[start:start + 7]))


def show_stats(garden):
    if garden.empty:
        print("\nNothing to count yet.")
        return

    moods = garden["mood"].astype(int)
    print(f"\nDays planted: {len(garden)}")
    print(f"Average mood: {moods.mean():.1f} / 5")

    print("\nMood count:")
    for score, amount in moods.value_counts().sort_index().items():
        name, plant = MOODS[score]
        print(f"  {plant} {name:<8} {'#' * amount}")

    best = garden.loc[moods.idxmax()]
    print(f"\nA lovely day: {best['date']} {best['note']}")


def main():
    garden = load_garden()
    print("🌼 Welcome to Mood Garden 🌼")

    while True:
        print("\n1) Plant today  2) See garden  3) Stats  4) Exit")
        choice = input("> ").strip()

        if choice == "1":
            garden = plant_today(garden)
        elif choice == "2":
            show_garden(garden)
        elif choice == "3":
            show_stats(garden)
        elif choice == "4":
            print("See you tomorrow 🌙")
            break
        else:
            print("Hmm, try 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
