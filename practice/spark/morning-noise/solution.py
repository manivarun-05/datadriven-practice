from pyspark.sql import functions as F

df = (
    server_logs
    .withColumn("log_hour", F.hour("log_timestamp"))
    .filter((F.col("log_level") == "WARN") & (F.col("log_hour") < 12))
)

df.show()
