from pyspark.sql import functions as F

df = (
    products.agg(
        F.round(
            F.avg(
                F.when(
                    (F.col("in_stock") == True) & (F.col("rating") >= 4.0), 1.0
                ).otherwise(0.0)
            ) * 100,
            1
        ).alias("pct_in_stock_high_rated")
    )
)
