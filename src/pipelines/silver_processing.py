import sys
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, udf, sha2, to_json, struct, lit, input_file_name, regexp_extract
from pyspark.sql.types import BooleanType, DecimalType

# Initialize Spark
spark = SparkSession.builder \
    .appName("BoE_Superior_Ingestion") \
    .config("spark.jars.packages", "io.delta:delta-spark_2.12:3.1.0,com.databricks:spark-xml_2.12:0.17.0") \
    .getOrCreate()

# Validator Logic
def validate_iso_logic(json_data):
    try:
        import json
        from data_contracts.chaps_iso20022_contract import CHAPSPaymentContract
        CHAPSPaymentContract(**json.loads(json_data))
        return True
    except Exception:
        return False

validate_udf = udf(validate_iso_logic, BooleanType())

def run_pipeline():
    print("🚀 Starting Unified Ingestion & Metadata Persistence...")

    # A. READ
    df_json = spark.read.option("multiLine", "true").json("data_lake/bronze/*.json")
    df_xml = spark.read.format("xml").option("rowTag", "FIToFICstmrCdtTrf").load("data_lake/bronze/*.xml")

    # B. UNIFY & CAPTURE METADATA
    # We use regexp_extract to pull the extension (json/xml) for the 'source_format' column
    df_unified = df_json.unionByName(df_xml, allowMissingColumns=True) \
        .withColumn("source_file", input_file_name()) \
        .withColumn("source_format", regexp_extract(col("source_file"), r"\.([a-z]+)$", 1))

    # C. GOVERNANCE & SECURITY
    # IMPORTANT: We keep 'is_valid' and 'source_format' in the final selection
    df_governed = df_unified.withColumn("is_valid", validate_udf(to_json(struct([col(c) for c in df_unified.columns])))) \
        .withColumn("instructed_amount", col("instructed_amount").cast(DecimalType(38, 2))) \
        .withColumn("debtor_account_masked", sha2(col("debtor_account"), 256)) \
        .withColumn("creditor_account_masked", sha2(col("creditor_account"), 256)) \
        .drop("debtor_account", "creditor_account")

    # D. WRITE TO SILVER (Keeping Metadata)
    df_governed.write.mode("overwrite").parquet("data_lake/silver/chaps_payments_clean")

    print(f"✅ Silver Layer Unified with Metadata. Total: {df_governed.count()}")
    df_governed.select("message_id", "is_valid", "source_format").show(5)

if __name__ == "__main__":
    run_pipeline()