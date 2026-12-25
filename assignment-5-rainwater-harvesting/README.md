# Assignment 5: Rainwater Harvesting and Water Conservation Calculator

**Module:** 5 - Social Issues and the Environment

## Objective

To develop a water conservation calculator for promoting sustainable development.

## Method

- V = A x R x C / 1000, where V is rainwater harvested (m³), A is rooftop area (m²), R is annual rainfall (mm) and C is collection efficiency (decimal)
- Annual demand (m³) = people x daily use (litres) x 365 / 1000
- Demand met (%) = V / annual demand x 100, shown as at most 100%

Sample check: V = 5000 x 800 x 0.8 / 1000 = 3200 m³. Demand = 500 x 45 x 365 / 1000 = 8212.5 m³. Demand met = 38.96%.

## Algorithm

1. Start.
2. Read the rooftop area, annual rainfall and collection efficiency. Ask again if a value is invalid.
3. Read the number of people and the daily water use per person.
4. Calculate V = A x R x C / 1000.
5. Calculate the annual water demand.
6. Calculate the percentage of demand met by rainwater.
7. If V is less than the demand, calculate the shortfall. Otherwise, calculate the surplus.
8. Display the results.
9. Display water conservation measures based on the results.
10. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Read area, rainfall, efficiency, people and daily use/]
    B --> C{Values valid?}
    C -- No --> B
    C -- Yes --> D["V = A x R x C / 1000"]
    D --> E["Demand = people x daily use x 365 / 1000"]
    E --> F["Demand met = V / demand x 100"]
    F --> G{V less than demand?}
    G -- Yes --> H[Shortfall = demand - V]
    G -- No --> I[Surplus = V - demand]
    H --> J[/Display results/]
    I --> J
    J --> K[/Display conservation measures/]
    K --> Z([Stop])
```

## How to run

```
python rainwater_calculator.py
```

## Sample input

The sample represents a small college campus.

| Input | Value |
|---|---:|
| Rooftop area | 5000 m² |
| Annual rainfall | 800 mm |
| Collection efficiency | 0.8 |
| Number of people | 500 |
| Daily water use per person | 45 litres |

The same values are in [`sample_input.txt`](sample_input.txt).

## Sample output

```text
RAINWATER HARVESTING AND WATER CONSERVATION CALCULATOR

Rooftop area (m2): 5000
Annual rainfall (mm): 800
Collection efficiency (decimal, e.g. 0.8): 0.8
Number of people: 500
Daily water use per person (litres): 45

============================================================
                          RESULTS
============================================================
Rainwater harvested per year    :     3,200.00 m3
                                     3,200,000 litres
Annual water demand             :     8,212.50 m3
Demand met by rainwater         :        38.96 %
Mains/groundwater saved         :     3,200.00 m3
Days of demand covered          :          142 days
Shortfall from other sources    :     5,012.50 m3

WATER CONSERVATION MEASURES
- Rainwater covers less than half of demand, so reduce use and reuse greywater.
- Install a first-flush diverter and filter, and keep storage tanks covered.
- Repair leaking taps and pipes promptly.
```

## Conclusion

The sample campus can harvest 3,200 m³ of rainwater a year, which meets 38.96% of its demand, or about 142 days of use. Rainwater cannot replace the main supply here, but it saves 3,200 m³ of mains or groundwater every year. The remaining 5,012.5 m³ can be reduced by reusing greywater and repairing leaks.
