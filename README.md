# Python Visit Summary

A small Python CLI tool that analyzes website visit data and prints a summary:
total visits, unique users, most active user, one-time vs returning visitors,
and a ranking sorted by visit count (with alphabetical tie-breaking).

Built as a learning project to practice Python `dict`, `set`, `sorted`,
`lambda`, and clean function structure.

## Features

- Normalizes usernames (`strip()` + `lower()` + removes `,.?!`)
- Counts visits per user using a `dict`
- Splits users into `one_time` and `returning` sets
- Ranks users by visit count (descending), alphabetical on ties
- Detects `most_active` user (returns `None` if no visits)
- Handles empty input safely
- Interactive CLI input with basic validation

## Requirements

- Python 3.8+
- No external dependencies

## Usage

Run the script:

```bash
python summarize_visits.py
