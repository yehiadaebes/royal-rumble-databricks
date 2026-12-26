# 1. Where the data comes from

The project started with a spreadsheet by Jason Campbell that ranked wrestlers by ring time, eliminations and appearances. It stopped in 2019. This project keeps the idea, carries it on to 2026, and adds the women's matches.

| Years | Matches | Source | How it was collected |
| --- | --- | --- | --- |
| 1988 to 2019 | Men's | [prowrestlinghistory.com](https://www.prowrestlinghistory.com/supercards/usa/wwf/rumble2.html) | Table copied into a text file |
| 2018 and 2019 | Women's and Greatest Royal Rumble | Same table layout | Table copied into a text file |
| 2020 to 2026 | Men's and women's | Wikipedia's page for each event | Table copied into a text file |
| New years | Men's and women's | WWE.com's match stats page | See [step 3](03-add-a-new-year.md) |

The files in `data/raw` are kept exactly as they were copied, including spelling mistakes. Fixes are made in the notebooks, so every change can be traced.

## Checked against WWE's own figures

WWE.com also publishes a table after each event. I compared 150 entrants from five matches (both 2020 matches, both 2024 matches and the 2022 women's match) with those pages:

- Elimination totals matched, apart from two in 2024. Pat McAfee eliminated himself, which does not count. WWE's table leaves out Tegan Nox eliminating Natalya, although it credits her on Natalya's own row.
- Ring times matched to within two seconds, apart from Charlotte Flair in 2020 (27:19 here, 26:19 on WWE.com).

WWE's pages: [2020 women](https://www.wwe.com/shows/royalrumble/2020/2020-womens-royal-rumble-match-results), [2020 men](https://www.wwe.com/shows/royalrumble/2020/2020-mens-royal-rumble-match-results), [2022 women](https://www.wwe.com/shows/royalrumble/2022/30-woman-royal-rumble-match-results), [2024](https://www.wwe.com/shows/royalrumble/2024/royal-rumble-match-stats-2024).

## Credits

Tables copied from Wikipedia are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The MIT License in this repo covers the code only. This is a fan project and is not connected to WWE.

**Next:** [2. Run it in Databricks](02-run-in-databricks.md)
