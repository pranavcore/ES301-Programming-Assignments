# Assignment 4: Environmental Pollution Monitoring and Analysis

**Module:** 4 - Environmental Pollution

## Objective

To analyse environmental pollution parameters and identify pollution levels.

## Method

AQI categories (CPCB, India):

| AQI | Category |
|---|---|
| 0-50 | Good |
| 51-100 | Satisfactory |
| 101-200 | Moderate |
| 201-300 | Poor |
| 301-400 | Very Poor |
| 401-500 | Severe |

The parameters have different units, so each is converted to a pollution index. **An index above 1 means the limit is crossed.**

| Parameter | Limit | Index |
|---|---|---|
| AQI | 100 | AQI / 100 |
| pH | 6.5-8.5 | distance from 7.5 (difference between pH and 7.5) |
| Turbidity | 5 NTU | turbidity / 5 |
| Dissolved oxygen | at least 5 mg/L | 5 / dissolved oxygen |
| Noise | entered by the user | noise / limit |

The index is a simple comparison made for this assignment, not an official standard. Decibels are logarithmic, so the noise index understates how much louder a site is.

## Algorithm

1. Start.
2. Read the number of sites (1 to 5).
3. For each site, read AQI, pH, turbidity, dissolved oxygen, noise and the permissible noise limit. Ask again if a value is invalid.
4. Classify the AQI into its category.
5. Check whether pH is between 6.5 and 8.5.
6. Compare turbidity, dissolved oxygen and noise with their limits.
7. Calculate the pollution index of every parameter.
8. Find the parameter with the highest index at each site and overall.
9. Display the report.
10. Display control measures for every parameter with an index above 1.
11. Draw the graph and save it.
12. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[/Read number of sites/]
    B --> C[/Read AQI, pH, turbidity, oxygen, noise and noise limit/]
    C --> D{Values valid?}
    D -- No --> C
    D -- Yes --> E{More sites?}
    E -- Yes --> C
    E -- No --> F[Classify AQI and check pH range]
    F --> G[Compare other readings with limits]
    G --> H[Calculate pollution index of each parameter]
    H --> I[Find highest index per site and overall]
    I --> J[/Display report/]
    J --> K{Any index above 1?}
    K -- Yes --> L[/Display control measures/]
    K -- No --> M[/Display: continue monitoring/]
    L --> N[/Draw and save graph/]
    M --> N
    N --> Z([Stop])
```

## How to run

```
python pollution_monitor.py
```

## Sample input

| Site | AQI | pH | Turbidity (NTU) | Dissolved oxygen (mg/L) | Noise (dB) | Noise limit (dB) |
|---|---:|---:|---:|---:|---:|---:|
| Residential | 85 | 7.2 | 3.5 | 6.8 | 52 | 55 |
| Industrial | 265 | 5.9 | 14 | 3.2 | 82 | 75 |
| Commercial | 140 | 7.8 | 6 | 5.5 | 71 | 65 |

The same values are in [`sample_input.txt`](sample_input.txt).

## Sample output

```text
ENVIRONMENTAL POLLUTION MONITORING AND ANALYSIS

Number of sites (1-5): 3

Site 1
  Site name: Residential
  AQI (0-500): 85
  Water pH (0-14): 7.2
  Turbidity (NTU): 3.5
  Dissolved oxygen (mg/L): 6.8
  Noise level (dB): 52
  Permissible noise limit (dB): 55

Site 2
  Site name: Industrial
  AQI (0-500): 265
  Water pH (0-14): 5.9
  Turbidity (NTU): 14
  Dissolved oxygen (mg/L): 3.2
  Noise level (dB): 82
  Permissible noise limit (dB): 75

Site 3
  Site name: Commercial
  AQI (0-500): 140
  Water pH (0-14): 7.8
  Turbidity (NTU): 6
  Dissolved oxygen (mg/L): 5.5
  Noise level (dB): 71
  Permissible noise limit (dB): 65

POLLUTION ANALYSIS REPORT

SITE: Residential
------------------------------------------------------------------------
Parameter           Reading       Limit        Index   Status
------------------------------------------------------------------------
Air (AQI)           85            <= 100        0.85   Satisfactory
Water pH            7.2           6.5-8.5       0.30   Normal
Turbidity           3.5 NTU       <= 5          0.70   Within limit
Dissolved oxygen    6.8 mg/L      >= 5          0.74   Within limit
Noise               52 dB         <= 55         0.95   Within limit
All parameters are within limits. Closest to its limit: Noise

SITE: Industrial
------------------------------------------------------------------------
Parameter           Reading       Limit        Index   Status
------------------------------------------------------------------------
Air (AQI)           265           <= 100        2.65   Poor
Water pH            5.9           6.5-8.5       1.60   Too acidic
Turbidity           14 NTU        <= 5          2.80   Too high
Dissolved oxygen    3.2 mg/L      >= 5          1.56   Too low
Noise               82 dB         <= 75         1.09   Exceeds by 7 dB
Most polluted parameter: Turbidity

SITE: Commercial
------------------------------------------------------------------------
Parameter           Reading       Limit        Index   Status
------------------------------------------------------------------------
Air (AQI)           140           <= 100        1.40   Moderate
Water pH            7.8           6.5-8.5       0.30   Normal
Turbidity           6 NTU         <= 5          1.20   Too high
Dissolved oxygen    5.5 mg/L      >= 5          0.91   Within limit
Noise               71 dB         <= 65         1.09   Exceeds by 6 dB
Most polluted parameter: Air (AQI)

Highest pollution index overall: Turbidity at Industrial (2.80)

PREVENTION AND CONTROL MEASURES
- Air (AQI) (Industrial, Commercial): Use public transport and cleaner fuels, control dust and stop open burning.
- Water pH (Industrial): Neutralise industrial effluent before discharge and find the source.
- Turbidity (Industrial, Commercial): Prevent soil erosion; use sedimentation and filtration.
- Dissolved oxygen (Industrial): Treat sewage before discharge, cut fertiliser runoff and aerate the water.
- Noise (Industrial, Commercial): Restrict horns and loudspeakers, add tree belts or barriers, maintain machines.

Chart saved as pollution_chart.png
```

### Graph

![Assignment 4: Environmental Pollution Monitoring and Analysis](pollution_chart.png)

## Conclusion

In the sample data, the residential site is within every limit, while the industrial site crosses all five. Turbidity at the industrial site is the most polluted parameter (index 2.80), closely followed by its air quality (2.65, Poor). At the commercial site, air quality is the main concern. Effluent treatment and emission control at the industrial site should come first.
