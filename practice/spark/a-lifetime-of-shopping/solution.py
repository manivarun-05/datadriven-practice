from pyspark.sql import functions as F

result_df = (
    users.join(transactions, on="user_id", how="inner")
    .groupBy("user_id", "username")
    .agg(
        F.min("transaction_date").alias("first_purchase"),
        F.max("transaction_date").alias("latest_purchase"),
        F.round(F.sum("total_amount"), 2).alias("lifetime_spend")
    )
    .drop("user_id")
    .orderBy(F.asc("username"))
)

result_df.show()
