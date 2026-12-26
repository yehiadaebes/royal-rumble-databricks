"""Minimal stand-ins for the Databricks globals, so the notebooks run on a laptop."""
import os

from IPython.display import HTML, display as _ipython_display
from pyspark.sql import DataFrame, SparkSession

spark = (
    SparkSession.builder.master("local[*]")
    .config("spark.sql.warehouse.dir", os.environ["LOCAL_WAREHOUSE"])
    .config("spark.driver.extraJavaOptions", f"-Dderby.system.home={os.environ['LOCAL_WAREHOUSE']}")
    .config("spark.sql.shuffle.partitions", "4")
    .config("spark.sql.session.timeZone", "UTC")
    .config("spark.ui.enabled", "false")
    .enableHiveSupport()
    .getOrCreate()
)
spark.sparkContext.setLogLevel("OFF")
for _schema in ("bronze", "silver", "gold"):  # 00_setup does this in Databricks
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {_schema}")


class _Widgets:
    _values = {}

    def text(self, name, default, label=None):
        self._values[name] = os.environ.get(f"LOCAL_{name.upper()}", default)

    def get(self, name):
        return self._values[name]


class _DBUtils:
    widgets = _Widgets()


dbutils = _DBUtils()


def display(value):
    if isinstance(value, DataFrame):
        value = HTML(value.limit(1000).toPandas().to_html(index=False))
    _ipython_display(value)
