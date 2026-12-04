-- Databricks notebook source
-- DBTITLE 1,Validate bronze table row counts
SELECT COUNT(*)
FROM banking.banking_schema.bronze_customers;


SELECT COUNT(*)
FROM banking.banking_schema.bronze_loans;


SELECT COUNT(*)
FROM banking.banking_schema.bronze_repayments;


SELECT COUNT(*)
FROM banking.banking_schema.bronze_collections;


-- COMMAND ----------

SELECT
    source_file_name,
    ingestion_timestamp,
    COUNT(*) AS total_records
FROM banking.banking_schema.bronze_repayments
GROUP BY
    source_file_name,
    ingestion_timestamp;
