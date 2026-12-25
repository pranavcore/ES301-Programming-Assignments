"""ES-301 Assignment 4: Environmental Pollution Monitoring and Analysis."""

import sys
from pathlib import Path

import matplotlib.pyplot as plt

CHART_FILE = Path(__file__).with_name("pollution_chart.png")

# Upper limit of each AQI category (CPCB, India)
AQI_CATEGORIES = [(50, "Good"), (100, "Satisfactory"), (200, "Moderate"),
                  (300, "Poor"), (400, "Very Poor"), (500, "Severe")]
AQI_LIMIT = 100          # upper end of "Satisfactory"
PH_MIN, PH_MAX = 6.5, 8.5
TURBIDITY_LIMIT = 5.0    # NTU
OXYGEN_MINIMUM = 5.0     # mg/L; lower values mean more pollution

PARAMETERS = ["Air (AQI)", "Water pH", "Turbidity", "Dissolved oxygen", "Noise"]
SITE_COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
MEASURES = {
    "Air (AQI)": "Use public transport and cleaner fuels, control dust and stop open burning.",
    "Water pH": "Neutralise industrial effluent before discharge and find the source.",
    "Turbidity": "Prevent soil erosion; use sedimentation and filtration.",
    "Dissolved oxygen": "Treat sewage before discharge, cut fertiliser runoff and aerate the water.",
    "Noise": "Restrict horns and loudspeakers, add tree belts or barriers, maintain machines.",
}


def ask(prompt):
    """Read one line. Echo it when input comes from a file, so the output is readable."""
    text = input(prompt).strip()
    if not sys.stdin.isatty():
        print(text)
    return text


def read_number(prompt, low, high, kind=float):
    while True:
        try:
            value = kind(ask(prompt))
        except ValueError:
            print("  Please enter a whole number." if kind is int else "  Please enter a number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please enter a value from {low} to {high}.")


def read_site(number, used_names):
    print(f"\nSite {number}")
    while True:
        name = ask("  Site name: ")
        if name and name not in used_names:
            break
        print("  Please enter a new, non-blank name.")
    return {
        "name": name,
        "aqi": read_number("  AQI (0-500): ", 0, 500),
        "ph": read_number("  Water pH (0-14): ", 0, 14),
        "turbidity": read_number("  Turbidity (NTU): ", 0, 10000),
        "oxygen": read_number("  Dissolved oxygen (mg/L): ", 0, 20),
        "noise": read_number("  Noise level (dB): ", 0, 200),
        "noise_limit": read_number("  Permissible noise limit (dB): ", 1, 200),
    }


def classify_aqi(aqi):
    for upper, category in AQI_CATEGORIES:
        if aqi <= upper:
            return category


def pollution_index(site):
    """Express every parameter on one scale: above 1 means the limit is crossed."""
    ph_middle = (PH_MIN + PH_MAX) / 2
    return {
        "Air (AQI)": site["aqi"] / AQI_LIMIT,
        "Water pH": abs(site["ph"] - ph_middle) / (PH_MAX - ph_middle),
        "Turbidity": site["turbidity"] / TURBIDITY_LIMIT,
        # Low oxygen is harmful, so the ratio is inverted. 0.1 avoids division by zero.
        "Dissolved oxygen": OXYGEN_MINIMUM / max(site["oxygen"], 0.1),
        "Noise": site["noise"] / site["noise_limit"],
    }


def print_site(site, index):
    readings = {
        "Air (AQI)": (f"{site['aqi']:g}", f"<= {AQI_LIMIT}", classify_aqi(site["aqi"])),
        "Water pH": (f"{site['ph']:g}", f"{PH_MIN}-{PH_MAX}",
                     "Normal" if PH_MIN <= site["ph"] <= PH_MAX else
                     "Too acidic" if site["ph"] < PH_MIN else "Too alkaline"),
        "Turbidity": (f"{site['turbidity']:g} NTU", f"<= {TURBIDITY_LIMIT:g}",
                      "Within limit" if site["turbidity"] <= TURBIDITY_LIMIT else "Too high"),
        "Dissolved oxygen": (f"{site['oxygen']:g} mg/L", f">= {OXYGEN_MINIMUM:g}",
                             "Within limit" if site["oxygen"] >= OXYGEN_MINIMUM else "Too low"),
        "Noise": (f"{site['noise']:g} dB", f"<= {site['noise_limit']:g}",
                  "Within limit" if site["noise"] <= site["noise_limit"] else
                  f"Exceeds by {site['noise'] - site['noise_limit']:g} dB"),
    }
    print(f"\nSITE: {site['name']}")
    print("-" * 72)
    print(f"{'Parameter':<20}{'Reading':<14}{'Limit':<12}{'Index':>6}   {'Status'}")
    print("-" * 72)
    for parameter, (reading, limit, status) in readings.items():
        print(f"{parameter:<20}{reading:<14}{limit:<12}{index[parameter]:>6.2f}   {status}")

    worst = max(index, key=index.get)
    if index[worst] > 1:
        print(f"Most polluted parameter: {worst}")
    else:
        print(f"All parameters are within limits. Closest to its limit: {worst}")


def print_measures(indices):
    print("\nPREVENTION AND CONTROL MEASURES")
    exceeded = False
    for parameter in PARAMETERS:
        sites = [name for name, index in indices.items() if index[parameter] > 1]
        if sites:
            exceeded = True
            print(f"- {parameter} ({', '.join(sites)}): {MEASURES[parameter]}")
    if not exceeded:
        print("- No limit is crossed. Continue regular monitoring.")


def draw_chart(indices):
    figure, axis = plt.subplots(figsize=(11, 6))
    width = 0.8 / len(indices)
    for number, (name, index) in enumerate(indices.items()):
        offset = (number - (len(indices) - 1) / 2) * width
        positions = [place + offset for place in range(len(PARAMETERS))]
        bars = axis.bar(positions, [index[p] for p in PARAMETERS], width * 0.92,
                        label=name, color=SITE_COLOURS[number])
        axis.bar_label(bars, fmt="%.2f", padding=3, fontsize=9, zorder=4,
                       bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.8})
    axis.axhline(1, color="#191919", linestyle="--", linewidth=1.2, label="Permissible limit (1.0)")
    axis.set_xticks(range(len(PARAMETERS)), PARAMETERS)
    axis.set_ylabel("Pollution index (reading relative to limit)")
    axis.set_title("Pollution levels compared with permissible limits")
    axis.spines[["top", "right"]].set_visible(False)
    axis.grid(axis="y", color="#e7e7e7")
    axis.set_axisbelow(True)
    axis.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3)
    figure.tight_layout()
    figure.savefig(CHART_FILE, dpi=150)
    print(f"\nChart saved as {CHART_FILE.name}")
    if sys.stdin.isatty():
        plt.show()


def main():
    print("ENVIRONMENTAL POLLUTION MONITORING AND ANALYSIS\n")
    count = read_number(f"Number of sites (1-{len(SITE_COLOURS)}): ", 1, len(SITE_COLOURS), int)
    sites = []
    for number in range(1, count + 1):
        sites.append(read_site(number, [site["name"] for site in sites]))

    indices = {site["name"]: pollution_index(site) for site in sites}
    print("\nPOLLUTION ANALYSIS REPORT")
    for site in sites:
        print_site(site, indices[site["name"]])

    worst_site, worst_parameter = max(
        ((name, parameter) for name in indices for parameter in PARAMETERS),
        key=lambda pair: indices[pair[0]][pair[1]])
    print(f"\nHighest pollution index overall: {worst_parameter} at {worst_site} "
          f"({indices[worst_site][worst_parameter]:.2f})")
    print_measures(indices)
    draw_chart(indices)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        sys.exit("\nInput ended before the program finished.")
