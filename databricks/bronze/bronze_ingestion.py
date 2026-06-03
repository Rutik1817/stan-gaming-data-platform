from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp

spark = (
    SparkSession.builder
    .appName("STAN Bronze Ingestion")
    .getOrCreate()
)

users_df = (
    spark.read
    .option("header", True)
    .csv("s3a://YOUR_BUCKET_NAME/bronze/raw/users.csv")
)

users_df = users_df.withColumn(
    "ingestion_timestamp",
    current_timestamp()
)

users_df.show(5)