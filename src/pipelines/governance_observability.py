from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, when, lit

spark = SparkSession.builder.appName("BoE_Governance_Observability").getOrCreate()

def run_governance_report():
    print("📋 Generating Data Quality & Governance Scorecard...")
    df_silver = spark.read.parquet("data_lake/silver/chaps_payments_clean")

    # Metrics calculation
    report = df_silver.select(
        count(lit(1)).alias("total_ingested"),
        count(when(col("is_valid") == True, 1)).alias("passed_contract"),
        count(when(col("is_valid") == False, 1)).alias("failed_contract")
    ).withColumn("data_health_score", (col("passed_contract") / col("total_ingested")) * 100)

    metrics = report.collect()[0]
    
    print("\n" + "="*60)
    print("🏛️  BANK OF ENGLAND: DATA GOVERNANCE & QUALITY REPORT")
    print("="*60)
    print(f"📈 Total Messages Processed:  {metrics['total_ingested']}")
    print(f"✅ ISO 20022 Contract Pass:   {metrics['passed_contract']}")
    print(f"❌ Quarantined (Failed):      {metrics['failed_contract']}")
    print(f"💎 Data Health Score:         {metrics['data_health_score']:.2f}%")
    print("-" * 60)
    
    print("🔗 DATA LINEAGE (Source Format Mix):")
    df_silver.groupBy("source_format").count().show()

if __name__ == "__main__":
    run_governance_report()