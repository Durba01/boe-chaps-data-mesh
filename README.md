# Bank of England: RTGS Modernisation & Data Mesh Platform
**Project: CHAPS ISO 20022 Governed Ingestion Engine**

## 🏛️ Executive Summary
This project demonstrates a production-grade implementation of a Federated Data Mesh architecture designed for the Bank of England's RTGS (Real-Time Gross Settlement) renewal. It solves the technical challenges of the ISO 20022 migration by providing an "All-Weather" ingestion engine capable of unifying multi-currency XML and JSON payloads into a governed Medallion Lakehouse.

## 🛠️ Tech Stack & Architectural Choice
- **Engine:** Apache Spark (PySpark 3.5) for distributed, high-throughput processing.
- **Storage:** Delta Lake / Parquet for ACID-compliant Medallion architecture (Bronze/Silver/Gold).
- **Governance:** Pydantic-based Data Contracts (Simulating Microsoft Purview/Unity Catalog).
- **Format Support:** Hybrid support for native ISO 20022 XML and modern Fintech JSON.
- **Precision:** Fixed-point DecimalType(38, 2) for zero-loss financial auditing.

## 🚀 Key Features
1. **Polymorphic Ingestion:** Automatically detects and unifies XML/JSON files into a standard internal format.
2. **Data Contract Enforcement:** Rejects messages that do not conform to the ISO 20022 pacs.008 logical model.
3. **Automated PII Masking:** Implements SHA-256 hashing on debtor/creditor account numbers at the Silver layer.
4. **Governance Observability:** Generates a real-time Data Health Score and Lineage report tracking source formats.

## 📂 Repository Structure
- `/data_contracts`: Strict logical models and validation rules.
- `/src/pipelines`: Medallion processing logic (Bronze -> Silver -> Gold).
- `/data_lake`: Simulated Azure Data Lake Storage layers.