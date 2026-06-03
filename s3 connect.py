from pyspark.sql import SparkSession

def create_spark_session():

    spark = (
        SparkSession.builder
        .appName("STAN Gaming Analytics")
        .config(
            "spark.hadoop.fs.s3a.aws.credentials.provider",
            "com.amazonaws.auth.DefaultAWSCredentialsProviderChain"
        )
        .getOrCreate()
    )

    return spark


if __name__ == "__main__":

    spark = create_spark_session()

    print("Spark Session Created Successfully")

    spark.stop()