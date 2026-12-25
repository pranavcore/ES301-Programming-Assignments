"""ES-301 Assignment 2: Food Chain and Energy Flow (10% energy transfer rule)."""

import sys
from pathlib import Path

import matplotlib.pyplot as plt

CHART_FILE = Path(__file__).with_name("energy_flow_chart.png")

LEVELS = ["Producers", "Primary consumers", "Secondary consumers", "Tertiary consumers"]
ECOSYSTEMS = {"Forest": "#257de0", "Grassland": "#f47230"}  # name: chart colour
TRANSFER_RATE = 0.10


def ask(prompt):
    """Read one line. Echo it when input comes from a file, so the output is readable."""
    text = input(prompt).strip()
    if not sys.stdin.isatty():
        print(text)
    return text


def read_positive(prompt):
    while True:
        try:
            value = float(ask(prompt))
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 < value < float("inf"):
            return value
        print("  Please enter a value greater than zero.")


def energy_flow(initial_energy):
    """Return a list of (level, available, transferred, lost)."""
    rows = []
    available = initial_energy
    for level in LEVELS:
        # The last level has no consumer above it, so it passes nothing on
        transferred = 0.0 if level == LEVELS[-1] else available * TRANSFER_RATE
        rows.append((level, available, transferred, available - transferred))
        available = transferred
    return rows


def print_table(name, rows):
    initial = rows[0][1]
    print(f"\n{name.upper()} ECOSYSTEM (energy in kcal/m2/year)")
    print("-" * 78)
    print(f"{'Trophic level':<22}{'Available':>14}{'Transferred':>14}{'Lost':>14}{'% of initial':>14}")
    print("-" * 78)
    for level, available, transferred, lost in rows:
        print(f"{level:<22}{available:>14,.2f}{transferred:>14,.2f}{lost:>14,.2f}"
              f"{available / initial * 100:>14.2f}")
    print("-" * 78)
    print(f"Total energy lost: {sum(row[3] for row in rows):,.2f}")


def print_comparison(flows):
    first, second = flows
    print(f"\nCOMPARISON OF {first.upper()} AND {second.upper()}")
    print("-" * 78)
    print(f"{'Trophic level':<22}{first:>16}{second:>16}{'Difference':>16}")
    print("-" * 78)
    for row_a, row_b in zip(flows[first], flows[second]):
        print(f"{row_a[0]:<22}{row_a[1]:>16,.2f}{row_b[1]:>16,.2f}{abs(row_a[1] - row_b[1]):>16,.2f}")
    print("-" * 78)

    energy_a, energy_b = flows[first][0][1], flows[second][0][1]
    if energy_a == energy_b:
        print("Both ecosystems have the same energy at every trophic level.")
    else:
        larger, smaller = (first, second) if energy_a > energy_b else (second, first)
        ratio = max(energy_a, energy_b) / min(energy_a, energy_b)
        print(f"{larger} has {ratio:.2f} times the energy of {smaller} at every trophic level.")


def draw_chart(flows):
    figure, axis = plt.subplots(figsize=(10, 6))
    width = 0.36
    for index, (name, rows) in enumerate(flows.items()):
        positions = [level + (index - 0.5) * (width + 0.02) for level in range(len(LEVELS))]
        values = [row[1] for row in rows]
        bars = axis.bar(positions, values, width, label=name, color=ECOSYSTEMS[name])
        axis.bar_label(bars, labels=[f"{v:,.4g}" if v < 1000 else f"{v:,.0f}" for v in values],
                       padding=3)
    # Each level is 10 times smaller, so a log scale keeps every bar visible
    axis.set_yscale("log")
    smallest = min(rows[-1][1] for rows in flows.values())
    largest = max(rows[0][1] for rows in flows.values())
    axis.set_ylim(smallest / 10, largest * 3)
    axis.set_xticks(range(len(LEVELS)), LEVELS)
    axis.set_ylabel("Energy available (kcal/m²/year, log scale)")
    axis.set_title("Energy available at each trophic level")
    axis.spines[["top", "right"]].set_visible(False)
    axis.grid(axis="y", color="#e7e7e7")
    axis.set_axisbelow(True)
    axis.legend(frameon=False)
    figure.tight_layout()
    figure.savefig(CHART_FILE, dpi=150)
    print(f"\nChart saved as {CHART_FILE.name}")
    if sys.stdin.isatty():
        plt.show()


def main():
    print("ECOSYSTEM ANALYSIS: FOOD CHAIN AND ENERGY FLOW\n")
    flows = {}
    for name in ECOSYSTEMS:
        initial = read_positive(f"{name} - energy at producer level (kcal/m2/year): ")
        flows[name] = energy_flow(initial)
    for name, rows in flows.items():
        print_table(name, rows)
    print_comparison(flows)
    draw_chart(flows)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        sys.exit("\nInput ended before the program finished.")
