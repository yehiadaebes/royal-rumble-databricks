# 4. Data decisions

Wrestling records differ between websites, usually because of the choices below.

## One person, many names

`data/reference/aliases.csv` maps 100+ ring names and misspellings to one name each. A few that are easy to get wrong:

| Name on the night | Counted as | Why |
| --- | --- | --- |
| Diesel (1994, 1996, 2011) | Kevin Nash | The original |
| Diesel (1997) | Kane | Played by Glenn Jacobs, who became Kane later that year |
| Saba Simba (1991) | Tony Atlas | Sometimes confused with Tito Santana, who was in the same match |
| El Grande Americano (2026, no. 12) | Ludwig Kaiser | Took over the mask while Chad Gable was injured |
| "The Original" El Grande Americano (2026, no. 13) | Chad Gable | Came back to reclaim it |
| Sin Cara (2013) and Sin Cara II | Listed separately | Two different people |
| Santina Marella (2020 women's match) | Santino Marella | Same person |

**How mistakes are caught:** if two people are wrongly merged, one name often appears twice in a match. The checks notebook looks for exactly that. The only real case is Mick Foley, who entered three times in 1998.

## Counting rules

- **Shared eliminations:** everyone involved gets one credit.
- **From 2020:** the published total for each wrestler is used. Before that, totals are counted from the "eliminated by" column.
- **Outside interference:** not counted, because the person was not in the match.
- **Eliminating yourself:** not counted.
- **No-shows:** people announced who never took part, such as Randy Savage in 1991, are left out.
- **Greatest Royal Rumble (2018):** included.
- **Men's and women's matches:** career totals add both together, so Nia Jax's 2019 men's match counts.

## Corrections

`data/reference/corrections.csv` lists all 11 changed values, each with a reason and a source. Two examples:

- Bret Hart was last out in 1997 but was listed at 29 seconds. It is now 21:12.
- Charlotte Flair was listed as eliminating herself in 2019. It was Becky Lynch.

## How close is it to other sources?

I compared the results with [Smark Out Moment's records page](https://www.smarkoutmoment.com/p/wwe-royal-rumble-statistics-records.html):

| Record | Compared | Result |
| --- | --- | --- |
| Appearances | 28 wrestlers | All match, except Nia Jax, whose men's match they list separately |
| Career eliminations | 82 wrestlers | 55 match exactly, and 77 are within one |
| Career time | 40 wrestlers | 33 are within five minutes |

The elimination gaps are mostly older shared eliminations. For time, some totals here are lower because the 1988 to 2019 source times a few matches differently. The largest gap is Sheamus, at about 17 minutes. Treat close rankings with care.

`03_checks` also lists ring times that cannot be right given who entered and left first, and that no second source has settled yet.
