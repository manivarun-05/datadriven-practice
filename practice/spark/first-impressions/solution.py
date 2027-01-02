from pyspark.sql import functions as F

df=(
  products.withColumn("name_prefix",F.substring(F.col("product_name"),1,3))
  .orderBy("product_id")
)
df.show()
