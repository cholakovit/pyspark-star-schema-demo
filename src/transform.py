from pyspark.sql import DataFrame
from pyspark.sql import functions as F

def run(orders: DataFrame, products: DataFrame) -> DataFrame:
    orders = orders.withColumn("quantity", F.col("quantity").cast("int"))
    orders = orders.withColumn("amount", F.col("amount").cast("double"))
    orders = orders.withColumn("order_date", F.col("order_date").cast("date"))
    products = products.withColumn("price", F.col("price").cast("double"))
    return orders.join(products, "product_id", "left")
