# Royal Rumble records with Databricks

Who has thrown out the most people? Which entry number wins most often? This project answers those questions for **every WWE Royal Rumble match from 1988 to 2026**, using PySpark in Databricks. It turns copied web tables into an [Excel file](output/royal_rumble_records.xlsx) with one tab per record.

![Bar chart of the ten wrestlers with the most career eliminations](docs/images/career_eliminations.png)

## A few answers

- **Most wins:** Steve Austin, with 3.
- **Most eliminations:** Kane, with 46 in total. The most in one match is 13, by Braun Strowman (2018) and Brock Lesnar (2020).
- **Most time in the ring:** Chris Jericho, at almost five hours.
- **Best entry numbers:** 27 and 30, with five winners each. Number 1 has four.
- **Most appearances without a win:** Kane, with 20.

## What's in the Excel file

| Tab | Tab |
| --- | --- |
| Wins | Shortest times |
| Winners by entry number | Longest and shortest winning times |
| Career eliminations | Appearances |
| Most eliminations in a match | Won on debut |
| Career time | Most entries, no win |
| Longest times | Runners-up |
| Match by match | All 1,490 entrants |

## How it works

```mermaid
flowchart LR
    A[Web tables<br>copied to text files] --> B[01 bronze<br>read 3 layouts]
    B --> C[02 silver<br>fix names, share credit]
    R[(aliases and<br>corrections)] --> C
    C --> D[03 checks<br>stop if wrong]
    D --> E[04 gold<br>14 records]
    E --> F[05 excel]
```

The hard part is the names. The files hold more than 570 ring names, but Isaac Yankem, a fake Diesel and Kane were all the same man. The tables also use short forms such as "Hart & Luger". The [checks notebook](notebooks/03_checks.ipynb) catches wrong matches by looking for things that cannot happen, such as one person appearing twice in a match.

## Run it yourself

1. [Where the data comes from](docs/01-where-the-data-comes-from.md)
2. [Run it in Databricks](docs/02-run-in-databricks.md), which is free
3. [Add a new year](docs/03-add-a-new-year.md) when WWE publishes the next one
4. [Data decisions](docs/04-data-decisions.md), and how the results compare with other sites

Or open any notebook to see it with its results.

## Limitations

- Sources disagree on some older ring times and shared eliminations. [The differences are listed here](docs/04-data-decisions.md#how-close-is-it-to-other-sources).
- The saved results come from running the same notebooks on open-source Spark, not a live Databricks workspace.
- Data is copied by hand once a year. Nothing is scraped automatically.

## Project layout

```text
data/raw/        results exactly as copied, one file per match
data/reference/  ring names, corrections and spelled-out eliminations
notebooks/       the Databricks notebooks
output/          the finished Excel file
docs/            guides
local/           run the notebooks without Databricks
tests/           checks on the finished Excel file
original/        the first pandas version
```

Code is under the [MIT License](LICENSE). Tables from Wikipedia are under CC BY-SA 4.0. This is a fan project and is not connected to WWE.
