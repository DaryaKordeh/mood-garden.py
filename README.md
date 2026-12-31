#  Mood Garden 🌷🌷

A tiny terminal app that turns your days into a garden.

I wanted to practice pandas on something I'd actually enjoy opening, not another list of student grades. So here it is: you tell it how your day went, and it plants something. Good days bloom, rough days wilt a little. That's allowed, real gardens do that too.

## What it does
- Log your mood (1 to 5) with a short note
- Shows your days as a garden, seven plants per row
- Gives you a few simple stats: average mood, mood counts, and one of your best days
- Saves everything to a local `garden.csv` file

## Run it

You need Python 3.8 or newer.

```bash
pip install -r requirements.txt
python mood_garden.py
```

The only external library is **pandas**, which handles all the data.

## What I practiced
Reading and writing CSV files, filtering rows, `concat`, `value_counts`, and keeping functions small enough that I can still understand them next week.

## Ideas for later
- A monthly view
- Editing older days
- Streaks, because who doesn't like a streak

## A small note
Your entries stay on your computer. If you push this project to GitHub, don't upload your `garden.csv`. It's your diary, after all.
