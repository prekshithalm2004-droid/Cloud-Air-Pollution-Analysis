from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, round

# Create Spark session
spark = (
    SparkSession.builder
    .appName("AirPollutionDistributedProcessing")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

# Load dataset
file_path = "datasets/raw/sample_air_pollution.csv"

df = spark.read.csv(
    file_path,
    header=True,
    inferSchema=True
)

print("\n========== ORIGINAL DATASET ==========")
df.show(5)

print("\n========== DATASET STRUCTURE ==========")
df.printSchema()

# City-wise pollution analysis
print("\n========== CITY-WISE POLLUTION ANALYSIS ==========")

city_analysis = df.groupBy("City").agg(
    round(avg("PM2_5"), 2).alias("Average_PM2_5"),
    round(avg("PM10"), 2).alias("Average_PM10"),
    round(avg("NO2"), 2).alias("Average_NO2"),
    round(avg("SO2"), 2).alias("Average_SO2"),
    round(avg("CO"), 2).alias("Average_CO"),
    round(avg("O3"), 2).alias("Average_O3")
)

city_analysis.show()

# Save processed results using Pandas
import os

output_path = "datasets/processed/city_pollution_analysis.csv"

os.makedirs("datasets/processed", exist_ok=True)

city_analysis.toPandas().to_csv(
    output_path,
    index=False
)

print("\nProcessed data saved successfully!")
print("Output file:", output_path)

spark.stop()
