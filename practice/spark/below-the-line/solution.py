from pyspark.sql import functions as F

result_df=(
  dq_checks.filter((F.col("severity")=='low') & (F.col("run_at")>='2026-01-01') & (F.col("run_at")<'2027-01-01'))
  .select(F.count("*").alias("low_severity_count"))
  
)
result_df.show()
