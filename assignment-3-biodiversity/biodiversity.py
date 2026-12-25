"""ES-301 Assignment 3: Biodiversity Assessment and Conservation Analysis."""

import csv
import sys
from pathlib import Path

FOLDER = Path(__file__).parent
SAMPLE_FILE = FOLDER / "sample_species.csv"
DATABASE_FILE = FOLDER / "biodiversity_database.csv"

FIELDS = ["name", "type", "category", "population"]
TYPES = ["Plant", "Animal"]
CATEGORIES = ["Common", "Endangered", "Endemic"]
LOW_POPULATION = 20  # below this count, a species is flagged for monitoring


def ask(prompt):
    """Read one line. Echo it when input comes from a file, so the output is readable."""
    text = input(prompt).strip()
    if not sys.stdin.isatty():
        print(text)
    return text


def read_count(prompt, minimum):
    while True:
        try:
            value = int(ask(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if value >= minimum:
            return value
        print(f"  Please enter a value of at least {minimum}.")


def read_choice(prompt, options):
    menu = ", ".join(f"{number}={option}" for number, option in enumerate(options, 1))
    while True:
        text = ask(f"{prompt} ({menu}): ")
        if text.isdecimal() and 1 <= int(text) <= len(options):
            return options[int(text) - 1]
        print(f"  Please enter a number from 1 to {len(options)}.")


def load_sample():
    with open(SAMPLE_FILE, newline="", encoding="utf-8") as file:
        return [{**row, "population": int(row["population"])} for row in csv.DictReader(file)]


def enter_species():
    records = []
    for number in range(1, read_count("Number of species: ", 1) + 1):
        print(f"\nSpecies {number}")
        while True:
            name = ask("  Name: ")
            if not name:
                print("  Name cannot be blank.")
            elif name.lower() in (record["name"].lower() for record in records):
                print("  This species is already recorded.")
            else:
                break
        records.append({
            "name": name,
            "type": read_choice("  Type", TYPES),
            "category": read_choice("  Category", CATEGORIES),
            "population": read_count("  Number of individuals: ", 0),
        })
    return records


def save_database(records):
    with open(DATABASE_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, FIELDS)
        writer.writeheader()
        writer.writerows(records)


def names_of(records):
    return ", ".join(record["name"] for record in records)


def print_report(records):
    count = len(records)
    population = sum(record["population"] for record in records)

    print("\nBIODIVERSITY DATABASE")
    print("-" * 64)
    print(f"{'Species':<28}{'Type':<10}{'Category':<14}{'Population':>12}")
    print("-" * 64)
    for record in records:
        print(f"{record['name']:<28}{record['type']:<10}{record['category']:<14}{record['population']:>12,}")
    print("-" * 64)

    print("\nPOPULATION ANALYSIS")
    print(f"Total number of species : {count}")
    print(f"Total population        : {population:,}")
    for category in CATEGORIES:
        group = [r for r in records if r["category"] == category]
        individuals = sum(r["population"] for r in group)
        print(f"{category:<11}: {len(group)} species ({len(group) / count * 100:.2f}%), "
              f"{individuals:,} individuals")
    lowest = min(record["population"] for record in records)
    rarest = [r for r in records if r["population"] == lowest]
    print(f"Lowest population       : {names_of(rarest)} ({lowest})")
    endangered = [r for r in records if r["category"] == "Endangered"]
    print(f"Endangered species      : {len(endangered) / count * 100:.2f}%")


def print_conservation(records):
    """Suggest measures that depend on what was recorded."""
    endangered = [r for r in records if r["category"] == "Endangered"]
    endemic = [r for r in records if r["category"] == "Endemic"]
    low = [r for r in records if r["population"] < LOW_POPULATION]

    print("\nCONSERVATION REPORT")
    if endangered:
        print(f"Endangered: {names_of(endangered)}")
        if any(r["type"] == "Animal" for r in endangered):
            print("  - Protect habitats and corridors, and strengthen anti-poaching patrols.")
            print("  - Support captive breeding and release where numbers are critical.")
        if any(r["type"] == "Plant" for r in endangered):
            print("  - Stop illegal felling; conserve seeds in seed banks and botanical gardens.")
    if endemic:
        print(f"Endemic: {names_of(endemic)}")
        print("  - Protect the native range and control invasive species there.")
    if low:
        print(f"Low population (below {LOW_POPULATION}): {names_of(low)}")
        print("  - Survey these species regularly and find the cause of low numbers.")
    print("General")
    print("  - Repeat the survey every season and involve the local community.")


def main():
    print("BIODIVERSITY ASSESSMENT AND CONSERVATION ANALYSIS\n")
    source = read_choice("Data source", ["Sample dataset", "Enter my own data"])
    records = load_sample() if source == "Sample dataset" else enter_species()
    save_database(records)
    print_report(records)
    print_conservation(records)
    print(f"\nDatabase saved as {DATABASE_FILE.name}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        sys.exit("\nInput ended before the program finished.")
