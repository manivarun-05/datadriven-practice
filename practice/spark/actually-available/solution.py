from pyspark.sql import functions as F

result = products.filter(F.col("in_stock") == True) \
                 .agg(F.count("*").alias("in_stock_count"))

result.show()
