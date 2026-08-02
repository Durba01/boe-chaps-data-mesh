from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum, count, format_number, current_timestamp
from pyspark.sql.types import DecimalType

# Initialize Spark
spark = SparkSession.builder \
    .appName("BoE_Gold_Economic_Product") \
    .getOrCreate()

def run_gold_pipeline():
    print("🏆 Starting Gold Pipeline: Generating Economic Intelligence...")

    # 1. READ FROM SILVER (The Cleaned & Governed data)
    df_silver = spark.read.parquet("data_lake/silver/chaps_payments_clean")

    # 2. FINANCIAL CLUSTERING
    # We group by currency and calculate total liquidity and volume.
    # We cast to DecimalType(38, 2) to ensure 100% precision for large amounts.
    gold_summary = df_silver.groupBy("currency") \
        .agg(
            count("message_id").alias("transaction_count"),
            sum(col("instructed_amount").cast(DecimalType(38, 2))).alias("total_liquidity_raw")
        )

    # 3. PROFESSIONAL FORMATTING
    # We remove scientific notation and add commas for the Governor's report.
    final_report = gold_summary.withColumn(
        "total_liquidity_formatted", 
        format_number(col("total_liquidity_raw"), 2)
    ).withColumn("report_generated_at", current_timestamp())

    # 4. WRITE TO GOLD LAYER
    final_report.write.mode("overwrite").parquet("data_lake/gold/economic_summary")

    # DISPLAY THE FINAL PROFESSIONAL REPORT
    print("\n--- BANK OF ENGLAND: DAILY SETTLEMENT SUMMARY ---")
    final_report.select(
        "currency", 
        "transaction_count", 
        "total_liquidity_formatted"
    ).show(truncate=False)

if __name__ == "__main__":
    run_gold_pipeline()