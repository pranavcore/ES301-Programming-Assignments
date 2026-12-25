"""ES-301 Assignment 5: Rainwater Harvesting and Water Conservation Calculator."""

import sys

DAYS_PER_YEAR = 365


def ask(prompt):
    """Read one line. Echo it when input comes from a file, so the output is readable."""
    text = input(prompt).strip()
    if not sys.stdin.isatty():
        print(text)
    return text


def read_number(prompt, maximum=float("inf"), kind=float):
    """Keep asking until a number above zero (and up to maximum) is entered."""
    while True:
        try:
            value = kind(ask(prompt))
        except ValueError:
            print("  Please enter a whole number." if kind is int else "  Please enter a number.")
            continue
        if 0 < value <= maximum and value != float("inf"):
            return value
        limit = "" if maximum == float("inf") else f" and at most {maximum:g}"
        print(f"  Please enter a value greater than 0{limit}.")


def harvested_volume(area, rainfall, efficiency):
    """V = A x R x C / 1000, in cubic metres."""
    return area * rainfall * efficiency / 1000


def annual_demand(people, litres_per_day):
    """Yearly demand in cubic metres (1 cubic metre = 1000 litres)."""
    return people * litres_per_day * DAYS_PER_YEAR / 1000


def print_report(volume, demand):
    fulfilled = volume / demand * 100
    print("\n" + "=" * 60)
    print("RESULTS".center(60))
    print("=" * 60)
    print(f"{'Rainwater harvested per year':<32}: {volume:>12,.2f} m3")
    print(f"{'':<32}  {volume * 1000:>12,.0f} litres")
    print(f"{'Annual water demand':<32}: {demand:>12,.2f} m3")
    print(f"{'Demand met by rainwater':<32}: {min(fulfilled, 100):>12.2f} %")
    print(f"{'Mains/groundwater saved':<32}: {min(volume, demand):>12,.2f} m3")
    print(f"{'Days of demand covered':<32}: {volume / demand * DAYS_PER_YEAR:>12.0f} days")
    if volume < demand:
        print(f"{'Shortfall from other sources':<32}: {demand - volume:>12,.2f} m3")
    else:
        print(f"{'Surplus for recharge':<32}: {volume - demand:>12,.2f} m3")
    return fulfilled


def print_measures(fulfilled, efficiency, litres_per_day):
    print("\nWATER CONSERVATION MEASURES")
    if fulfilled >= 100:
        print("- Send surplus rainwater to recharge pits or borewells.")
    elif fulfilled >= 50:
        print("- Use rainwater for flushing, washing and gardening; treat it before drinking.")
    else:
        print("- Rainwater covers less than half of demand, so reduce use and reuse greywater.")
    if efficiency < 0.75:
        print("- Improve collection: clean the roof and gutters, and seal leaks.")
    if litres_per_day > 135:
        print("- Daily use is above 135 litres per person; fit low-flow taps and dual-flush toilets.")
    print("- Install a first-flush diverter and filter, and keep storage tanks covered.")
    print("- Repair leaking taps and pipes promptly.")


def main():
    print("RAINWATER HARVESTING AND WATER CONSERVATION CALCULATOR\n")
    area = read_number("Rooftop area (m2): ")
    rainfall = read_number("Annual rainfall (mm): ")
    efficiency = read_number("Collection efficiency (decimal, e.g. 0.8): ", maximum=1)
    people = read_number("Number of people: ", kind=int)
    litres_per_day = read_number("Daily water use per person (litres): ")

    volume = harvested_volume(area, rainfall, efficiency)
    demand = annual_demand(people, litres_per_day)
    fulfilled = print_report(volume, demand)
    print_measures(fulfilled, efficiency, litres_per_day)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        sys.exit("\nInput ended before the program finished.")
