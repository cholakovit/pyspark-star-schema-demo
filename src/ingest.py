from pathlib import Path
from typing import Tuple

from pyspark.sql import DataFrame, SparkSession

DATA_RAW = Path(__file__).resolve().parent.parent / "data" / "raw"

def run(spark: SparkSession) -> Tuple[DataFrame, DataFrame]:
    orders = spark.read.option("header", True).csv(str(DATA_RAW / "orders.csv"))
    products = spark.read.option("header", True).csv(str(DATA_RAW / "products.csv"))
    return orders, products
