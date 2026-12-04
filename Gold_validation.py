# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM banking.banking_schema.gold_portfolio_summary
# MAGIC LIMIT 20;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM banking.banking_schema.gold_repayment_performance
# MAGIC LIMIT 20;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM banking.banking_schema.gold_overdue_aging
# MAGIC LIMIT 20;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM banking.banking_schema.gold_collection_performance
# MAGIC LIMIT 20;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     COUNT(*) AS silver_emis
# MAGIC FROM banking.banking_schema.silver_repayments;
# MAGIC
# MAGIC
# MAGIC SELECT
# MAGIC     SUM(emis_due) AS gold_emis
# MAGIC FROM banking.banking_schema.gold_repayment_performance;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     COUNT(*) AS silver_emis
# MAGIC FROM banking.banking_schema.silver_repayments;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     SUM(emi_amount - amount_paid) AS silver_overdue_amount
# MAGIC FROM banking.banking_schema.silver_repayments
# MAGIC WHERE repayment_status IN ('OVERDUE', 'PARTIAL');
# MAGIC
# MAGIC
# MAGIC SELECT
# MAGIC     SUM(overdue_amount) AS gold_overdue_amount
# MAGIC FROM banking.banking_schema.gold_overdue_aging;
# MAGIC