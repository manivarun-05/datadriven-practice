from pyspark.sql import functions as F

result_df=(
  ci_builds.groupBy("repo_name")
  .agg(F.count(F.when(F.col("status")=='success',1)).alias("success_count"))
  .orderBy(F.col("success_count").desc())
)
result_df.show()
