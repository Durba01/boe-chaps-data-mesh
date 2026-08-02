# Bank of England: Project CHAPS-MESH
**Target State Architecture for ISO 20022 High-Value Payment Modernisation**

## 🏛️ Executive Summary
Project **CHAPS-MESH** is a production-grade simulation of a Governed Data Mesh platform designed to solve the three existential data challenges currently facing the Bank of England: the **ISO 20022 "Data Tsunami,"** **Centralized IT Bottlenecks**, and **Data Trust/Governance Transparency**.

This platform demonstrates how to transition from legacy, row-based SQL architectures to a modern **Medallion Lakehouse** on Azure Databricks. It provides an "All-Weather" ingestion engine that unifies native ISO 20022 XML messages and modern JSON payloads into a single, high-precision, audit-ready source of truth.

---

## 🛰️ System Architecture Blueprint
```text
=========================================================================================================
                               PROJECT CHAPS-MESH: SYSTEM ARCHITECTURE BLUEPRINT
=========================================================================================================

[FINANCIAL SOURCES]              [INGESTION & GOVERNANCE]           [MEDALLION LAKEHOUSE]           [DOMAIN CONSUMPTION]

[ISO 20022 (XML)] ──────────┐                                                                 ┌───> [Monetary Policy]
(pacs.008 Core)            │                                                                 │     (Liquidity Analysis)
                           │                                                                 │
[FINTECH API (JSON)] ──────┼───> [Polymorphic Spark Engine] ───> [BRONZE: RAW ADLS GEN2] ────┤───> [Prudential Reg]
(Modern Rails)             │     (Format-Agnostic Ingestion)     (Immutable Evidence)         │     (Systemic Risk)
                           │                                                                 │
[LEGACY SWIFT] ────────────┤               │                                 │               └───> [BoE Dashboard]
(CSV/MT Messages)          │               │                                 │                     (Governor's UI)
                           │               V                                 V
[CENTRAL BANK INTEL] ──────┘     [Pydantic Data Contract] ─────> [SILVER: GOVERNED DELTA]
                                 (FIBO/ISO Logic Validation)     (PII Masking & Lineage)

=========================================================================================================
* INFRASTRUCTURE: Azure Databricks (Spark 3.5) | Microsoft Purview (Lineage) | Unity Catalog (Access Control)
=========================================================================================================

Here is the formatted Markdown content for your **README.md**. It is structured with high-impact icons and bold strategic terms to ensure it captures the attention of the Bank of England's hiring managers and technical leadership.

---

## 📖 The Narrative: Solving the Bank's Strategic Challenges

### 1. The ISO 20022 "Data Tsunami"
The migration to **ISO 20022** is not just a format change; it is a 10x increase in data complexity. Traditional row-based SQL databases are ill-equipped for these deeply nested, high-volume XML structures. 
*   **Our Solution:** I implemented a **Polymorphic Ingestion Engine** using Apache Spark. By treating data as a "Climate-Proof" stream, our architecture parses complex XML and JSON into a unified schema, ensuring the Bank can ingest massive financial telemetry without performance degradation or schema-drift.

### 2. From Data Monolith to Data Mesh
The Bank's strategic goal is to move toward domain-based ownership. To achieve this, Project **CHAPS-MESH** treats **Data as a Product**. 
*   **Our Solution:** We implement a **Medallion Pipeline** (Bronze -> Silver -> Gold) to ensure data is refined for specific institutional needs:
    *   **Bronze:** Acts as the immutable **"Legal Evidence"** layer, preserving raw ISO 20022 messages for 100% auditability.
    *   **Silver:** Provides a **"Governed Sandbox"** for regulators, where data is cleaned, unified, and PII is automatically masked via SHA-256 hashing.
    *   **Gold:** Delivers **"Economic Intelligence Products"**—multi-currency liquidity clusters that are formatted for high-precision financial reporting and ready for the Governor's scorecard.

### 3. Engineering "Trust" through Governance
In central banking, a rounding error or a data hallucination is a systemic risk.
*   **Our Solution:** I moved Governance **"Left"** in the development lifecycle. By integrating **Pydantic Data Contracts** and **FIBO-aligned logical models** directly into the Spark executors, we ensure all data is **"Correct by Construction."** We provide a Governance Scorecard that tracks Data Health and Lineage, simulating the transparency and oversight required by **Microsoft Purview**.

---

## 🛠️ Technical Implementation Specs

*   **High-Precision Financials:** Implemented `DecimalType(38, 2)` across all layers to eliminate scientific notation and ensure audit-grade accuracy for multi-billion pound bank-to-bank settlements.
*   **Multi-Currency Interoperability:** Native support for **GBP, USD, and EUR** clustering, enabling the Bank to monitor cross-border liquidity risk within a single unified view.
*   **Security by Design:** Automated PII obfuscation at the Silver layer (hashing account numbers), ensuring a **"Zero-Trust"** posture is maintained before data ever reaches analytical or policy domains.
*   **Metadata Persistence:** Every record carries its `source_file` and `source_format` metadata, providing the **"Holy Grail" of data lineage** required for internal and external regulatory audits.

---

## 🚀 Future Implementation RoadMap (BoE Target State)

*   **Unity Catalog Integration:** Migrating our local Pydantic contracts into **Databricks Unity Catalog** to enforce federated access control and attribute-based security across the Bank.
*   **Real-Time Contagion Mapping:** Extending the Gold layer output into a **Neo4j Graph Database** to map interbank counterparty risk and simulate systemic contagion in real-time.
*   **Purview Automated Scanning:** Wiring the Silver metadata logs into **Microsoft Purview** to automate the generation of the Bank’s enterprise data catalog and regulatory compliance reports.