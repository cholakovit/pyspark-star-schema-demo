from pyspark.sql import SparkSession

from src.ingest import run as ingest
from src.transform import run as transform
from src.model import run as model

def main():
    spark = (
        SparkSession.builder
        .master("local-cluster[2, 2, 1024]")
        .appName("data_modeling_demo")
        .config("spark.driver.memory", "512m")
        .getOrCreate()
    )
    orders, products = ingest(spark)
    joined = transform(orders, products)
    model(joined)
    spark.stop()

if __name__ == "__main__":
    main()
