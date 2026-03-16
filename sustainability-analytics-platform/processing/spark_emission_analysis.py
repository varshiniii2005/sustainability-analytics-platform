import os

# Fix for Windows pyspark
os.environ["PYSPARK_PYTHON"] = "python"
os.environ["PYSPARK_DRIVER_PYTHON"] = "python"

from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, max

# Create Spark session
spark = (
    SparkSession.builder
    .appName("Emission Analysis")
    .master("local[*]")
    .config("spark.hadoop.fs.permissions.enabled", "false")
    .config("spark.hadoop.mapreduce.fileoutputcommitter.marksuccessfuljobs", "false")
    .getOrCreate()
)

# Read dataset
data = spark.read.csv(
    "data/emissions_dataset.csv",
    header=True,
    inferSchema=True
)
from pyspark.sql.functions import col

data = data.withColumn(
    "total_emissions",
    col("energy_consumption") * 0.000233
)
from pyspark.sql.functions import sum

print("\n=== DAILY EMISSIONS ===")

daily_emissions = data.groupBy("date").sum("total_emissions")

daily_emissions.show()
daily_emissions.toPandas().to_csv("data/daily_emissions.csv", index=False)
print("\n=== SAMPLE DATA ===")
data.show(5)

print("\n=== SCHEMA ===")
data.printSchema()

# Average emissions
print("\n=== AVERAGE EMISSIONS ===")
avg_emissions = data.select(avg("total_emissions"))
avg_emissions.show()

# Maximum emissions
print("\n=== MAX EMISSIONS ===")
max_emissions = data.select(max("total_emissions"))
max_emissions.show()

# Global average (same as groupBy())
print("\n=== GLOBAL AVG ===")
data.groupBy().avg("total_emissions").show()

# Save processed data
# Convert Spark DataFrame to Pandas
pandas_df = data.toPandas()

# Save as CSV
pandas_df.to_csv("data/spark_processed.csv", index=False)

print("\nData saved to data/spark_processed.csv")

spark.stop()