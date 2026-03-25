from pathlib import Path
from pyspark.sql import DataFrame
from pyspark.sql import functions as F

DATA_MART = Path(__file__).resolve().parent.parent / "data" / "mart"

def run(joined: DataFrame) -> None:
    DATA_MART.mkdir(parents=True, exist_ok=True)
    fact_sales = joined.select(
        F.col("order_id"),
        F.col("customer_id"),
        F.col("product_id"),
        F.col("quantity"),
        F.col("amount"),
        F.col("order_date"),
        (F.col("quantity") * F.col("price")).alias("revenue")
    )
    dim_product = joined.select("product_id", "name", "category", "price").distinct()
    fact_sales.write.mode("overwrite").parquet(str(DATA_MART / "fact_sales"))
    dim_product.write.mode("overwrite").parquet(str(DATA_MART / "dim_product"))