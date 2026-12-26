# 2. Run it in Databricks

This works on [Databricks Free Edition](https://www.databricks.com/learn/free-edition), so no payment or Azure account is needed.

1. **Bring in the code.** Select **Workspace > Create > Git folder** and paste this repository's URL.
2. **Set up once.** Open `notebooks/00_setup`, connect to **Serverless** and select **Run all**.
3. **Upload the files.** In **Catalog**, open `royal_rumble > bronze` and upload:
   - everything in `data/raw` to the `raw` volume
   - everything in `data/reference` to the `reference` volume
4. **Run the notebooks in order:** `01_bronze`, `02_silver`, `03_checks`, `04_gold`, `05_excel`.
5. **Get the Excel file.** Open `royal_rumble > gold > output` and download `royal_rumble_records.xlsx`.

## Run all five with one click

Open **Jobs & Pipelines > Create > Job** and name it `royal_rumble_refresh`. Add five notebook tasks, each one depending on the task before it. Then select **Run now**.

Or use the Databricks CLI, after adding your workspace URL to `databricks.yml`:

```bash
databricks bundle deploy
databricks bundle run royal_rumble_refresh
```

## Run it on your own computer instead

You need Python 3.10+ and Java 17+, on macOS, Linux or WSL.

```bash
pip install -r requirements.txt
python local/run_notebooks.py
pytest
```

**Next:** [3. Add a new year](03-add-a-new-year.md)
