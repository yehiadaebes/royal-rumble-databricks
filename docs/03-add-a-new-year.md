# 3. Add a new year

WWE publishes a stats page after each Royal Rumble. Adding it takes a few minutes.

1. Search WWE.com for "Royal Rumble match stats" and the year. [This is the 2026 page](https://www.wwe.com/article/2026-royal-rumble-match-stats).
2. Select the men's table, **including its header row** (`No.  Superstar  Eliminated  Eliminated By  Time`), and copy it.
3. Paste it into a plain text editor and save it as `2027 Men.txt`, using the UTF-8 encoding. The name matters, because it tells the notebook the year and the match.
4. Do the same for the women's table: `2027 Women.txt`.
5. Upload both files to the `raw` volume and run the job.

`data/raw/_TEMPLATE new year.txt` shows the layout. There must be a tab between columns. Browsers add tabs when you copy a table.

## Check the names

Open the results of `03_checks` and look at **Eliminated by someone outside the match**. A name there usually means one of these:

| What you see | What to do |
| --- | --- |
| A spelling mistake, such as "Rhea Ripleu" | Add it to `aliases.csv` |
| A new name for an existing wrestler | Add it to `aliases.csv` |
| A team name, such as "Damage CTRL" | Add one row per person to `eliminator_names.csv` |
| Someone who really did interfere | Nothing. They are left out of the records |

If a value on the page is clearly wrong, leave the text file alone and add a row to `corrections.csv` with your source. Then upload the changed CSV to the `reference` volume and run the job again.

WWE's tables do not give the order of elimination. The runner-up is therefore left blank for matches copied from WWE.com. Every other record works as normal.
