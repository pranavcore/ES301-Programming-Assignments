# Assignment 3: Biodiversity Assessment and Conservation Analysis

**Module:** 3 - Biodiversity and Its Conservation

## Objective

To develop a simple biodiversity monitoring system.

## Method

- Each record holds the species name, type (plant or animal), category and number of individuals.
- Endangered species (%) = number of endangered species / total number of species x 100
- A species with fewer than 20 individuals is flagged for monitoring.

Each species has one category. A species that is both endemic and endangered is recorded as endangered, the more urgent of the two. The records are saved in `biodiversity_database.csv`, which is replaced on every run.

## Algorithm

1. Start.
2. Ask whether to load the sample dataset or enter new data.
3. Load the sample file, or read the name, type, category and population of each species. Ask again if a value is invalid.
4. Save the records to the database file.
5. Count the species and add up their populations.
6. Count the species in each category.
7. Find the species with the lowest population.
8. Calculate the percentage of endangered species.
9. Display the database and the population analysis.
10. Display conservation measures for the endangered, endemic and low-population species found.
11. Stop.

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B{Use sample dataset?}
    B -- Yes --> C[/Load sample_species.csv/]
    B -- No --> D[/Read name, type, category and population/]
    D --> E{Valid?}
    E -- No --> D
    E -- Yes --> F{More species?}
    F -- Yes --> D
    F -- No --> G[Save database file]
    C --> G
    G --> H[Calculate total species and population]
    H --> I[Count each category; find lowest population]
    I --> J[Calculate percentage of endangered species]
    J --> K[/Display database and analysis/]
    K --> L[/Display conservation measures/]
    L --> Z([Stop])
```

## How to run

```
python biodiversity.py
```

## Sample input

Option `1` loads the ten species in [`sample_species.csv`](sample_species.csv). Option `2` lets you type your own species. The population figures are illustrative.

The same values are in [`sample_input.txt`](sample_input.txt).

## Sample output

```text
BIODIVERSITY ASSESSMENT AND CONSERVATION ANALYSIS

Data source (1=Sample dataset, 2=Enter my own data): 1

BIODIVERSITY DATABASE
----------------------------------------------------------------
Species                     Type      Category        Population
----------------------------------------------------------------
Neem                        Plant     Common                 120
Banyan                      Plant     Common                  18
Tulsi                       Plant     Common                  85
Red Sanders                 Plant     Endangered               9
Neelakurinji                Plant     Endemic                 60
Indian Peafowl              Animal    Common                  42
House Sparrow               Animal    Common                 150
Asian Elephant              Animal    Endangered               6
Lion-tailed Macaque         Animal    Endangered              14
Malabar Giant Squirrel      Animal    Endemic                 22
----------------------------------------------------------------

POPULATION ANALYSIS
Total number of species : 10
Total population        : 526
Common     : 5 species (50.00%), 415 individuals
Endangered : 3 species (30.00%), 29 individuals
Endemic    : 2 species (20.00%), 82 individuals
Lowest population       : Asian Elephant (6)
Endangered species      : 30.00%

CONSERVATION REPORT
Endangered: Red Sanders, Asian Elephant, Lion-tailed Macaque
  - Protect habitats and corridors, and strengthen anti-poaching patrols.
  - Support captive breeding and release where numbers are critical.
  - Stop illegal felling; conserve seeds in seed banks and botanical gardens.
Endemic: Neelakurinji, Malabar Giant Squirrel
  - Protect the native range and control invasive species there.
Low population (below 20): Banyan, Red Sanders, Asian Elephant, Lion-tailed Macaque
  - Survey these species regularly and find the cause of low numbers.
General
  - Repeat the survey every season and involve the local community.

Database saved as biodiversity_database.csv
```

## Conclusion

The sample dataset has 10 species and 526 individuals. Three species (30%) are endangered, but they make up only 29 individuals, and the Asian Elephant has the lowest population (6). The Banyan is common yet has a low count here, which shows that local surveys are needed along with national status lists. Habitat protection, seed banks and regular monitoring are the main measures suggested.
