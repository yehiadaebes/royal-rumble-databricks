"""Run the pipeline on a laptop with open-source Spark. No Databricks account needed.

    python local/run_notebooks.py

Tables go to local/output/ and the Excel file to output/.
Needs Java 17 or later, on macOS, Linux or WSL.
"""
import argparse
import os
import shutil
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "local" / "output"
NOTEBOOKS = ["01_bronze", "02_silver", "03_checks", "04_gold", "05_excel"]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--raw", default=str(ROOT / "data" / "raw"), help="folder with the match files")
    parser.add_argument("--excel", default=str(ROOT / "output"), help="folder for the Excel file")
    parser.add_argument("--save-outputs", action="store_true", help="also update the results shown in notebooks/")
    args = parser.parse_args()

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    Path(args.excel).mkdir(parents=True, exist_ok=True)
    os.environ.update(LOCAL_CATALOG="spark_catalog", LOCAL_RAW_PATH=str(Path(args.raw).resolve()),
                      LOCAL_REFERENCE_PATH=str(ROOT / "data" / "reference"), LOCAL_OUTPUT_PATH=str(Path(args.excel).resolve()),
                      LOCAL_WAREHOUSE=str(WORK / "warehouse"), PYTHONPATH=str(ROOT / "local"))
    for name in NOTEBOOKS:
        source = ROOT / "notebooks" / f"{name}.ipynb"
        notebook = nbformat.read(source, as_version=4)
        pip_cells = [c for c in notebook.cells if c.source.startswith("%pip")]
        saved = [c.source for c in pip_cells]
        for cell in pip_cells:
            cell.source = "# installed from requirements.txt"
        notebook.cells.insert(0, nbformat.v4.new_code_cell("from databricks_shim import spark, dbutils, display"))
        NotebookClient(notebook, timeout=900, kernel_name="python3", resources={"metadata": {"path": str(WORK)}}).execute()
        notebook.cells.pop(0)
        for cell, text in zip(pip_cells, saved):
            cell.source = text
        for number, cell in enumerate((c for c in notebook.cells if c.cell_type == "code"), 1):
            cell.execution_count = number
            cell.metadata.pop("execution", None)
            cell.outputs = [o for o in cell.outputs if o.get("name") != "stderr"]
            for output in cell.outputs:
                if "execution_count" in output:
                    output["execution_count"] = number
        nbformat.write(notebook, source if args.save_outputs else WORK / f"{name}.ipynb")
        print(f"{name}: passed")


if __name__ == "__main__":
    main()
