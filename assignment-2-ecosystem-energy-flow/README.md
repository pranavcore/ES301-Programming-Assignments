# Assignment 2: Ecosystem Analysis - Food Chain and Energy Flow

**Module:** 2 - Ecosystems

## Objective

To understand energy flow through different trophic levels.

## Method

- Energy transferred to the next level = 10% of the energy available
- Energy lost = energy available - energy transferred

Tertiary consumers have no level above them, so all their energy is counted as lost (respiration, heat and decomposition). The graph uses a log scale because each level has one-tenth the energy of the level below.

## Algorithm

1. Start.
2. Read the producer-level energy of the forest and the grassland. Ask again if a value is invalid.
3. For each ecosystem, set the available energy to the producer energy.
4. At each trophic level, transferred = 10% of available (zero at the last level).
5. Calculate lost = available - transferred.
6. Set the available energy of the next level to the transferred energy, and repeat for all four levels.
7. Display the energy distribution table of each ecosystem.
8. Display the comparison of the two ecosystems.
9. Draw the graph and save it.
10. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Read producer energy of forest and grassland/]
    B --> C{Values greater than 0?}
    C -- No --> B
    C -- Yes --> D[Take next ecosystem; available = producer energy]
    D --> E{Last trophic level?}
    E -- No --> F[Transferred = 10% of available]
    E -- Yes --> G[Transferred = 0]
    F --> H[Lost = available - transferred]
    H --> I[Next level: available = transferred]
    I --> E
    G --> J[Lost = available]
    J --> K{More ecosystems?}
    K -- Yes --> D
    K -- No --> L[/Display tables and comparison/]
    L --> M[/Draw and save graph/]
    M --> Z([Stop])
```

## How to run

```
python energy_flow.py
```

## Sample input

| Ecosystem | Energy at producer level (kcal/m²/year) |
|---|---:|
| Forest | 20000 |
| Grassland | 8000 |

The same values are in [`sample_input.txt`](sample_input.txt).

## Sample output

```text
ECOSYSTEM ANALYSIS: FOOD CHAIN AND ENERGY FLOW

Forest - energy at producer level (kcal/m2/year): 20000
Grassland - energy at producer level (kcal/m2/year): 8000

FOREST ECOSYSTEM (energy in kcal/m2/year)
------------------------------------------------------------------------------
Trophic level              Available   Transferred          Lost  % of initial
------------------------------------------------------------------------------
Producers                  20,000.00      2,000.00     18,000.00        100.00
Primary consumers           2,000.00        200.00      1,800.00         10.00
Secondary consumers           200.00         20.00        180.00          1.00
Tertiary consumers             20.00          0.00         20.00          0.10
------------------------------------------------------------------------------
Total energy lost: 20,000.00

GRASSLAND ECOSYSTEM (energy in kcal/m2/year)
------------------------------------------------------------------------------
Trophic level              Available   Transferred          Lost  % of initial
------------------------------------------------------------------------------
Producers                   8,000.00        800.00      7,200.00        100.00
Primary consumers             800.00         80.00        720.00         10.00
Secondary consumers            80.00          8.00         72.00          1.00
Tertiary consumers              8.00          0.00          8.00          0.10
------------------------------------------------------------------------------
Total energy lost: 8,000.00

COMPARISON OF FOREST AND GRASSLAND
------------------------------------------------------------------------------
Trophic level                   Forest       Grassland      Difference
------------------------------------------------------------------------------
Producers                    20,000.00        8,000.00       12,000.00
Primary consumers             2,000.00          800.00        1,200.00
Secondary consumers             200.00           80.00          120.00
Tertiary consumers               20.00            8.00           12.00
------------------------------------------------------------------------------
Forest has 2.50 times the energy of Grassland at every trophic level.

Chart saved as energy_flow_chart.png
```

### Graph

![Assignment 2: Ecosystem Analysis - Food Chain and Energy Flow](energy_flow_chart.png)

## Conclusion

Only 0.1% of the producer energy reaches the tertiary consumers: 20 of 20,000 kcal/m²/year in the forest and 8 of 8,000 in the grassland. This is why food chains are short and top predators are few. Both ecosystems follow the same 10% pattern, so the forest keeps 2.5 times the energy of the grassland at every level.
