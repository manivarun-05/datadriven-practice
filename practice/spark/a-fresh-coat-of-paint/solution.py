from pyspark.sql import functions as F

df =(
    page_views.groupBy(F.lower("page_url"))
    .agg(F.count("view_id").alias("view_count"))
    .orderBy(F.desc("view_count"))
    
    )
    
df.show()
