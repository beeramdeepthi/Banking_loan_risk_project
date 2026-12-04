# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
from pyspark import pipelines as dp


from pyspark.sql import functions as F
from pyspark.sql.window import Window




def clean_text(df, columns):


    for column_name in columns:


        df = df.withColumn(
            column_name,
            F.trim(F.col(column_name))
        )


    return df




def to_date_safe(df, column_name, date_format):


    return df.withColumn(
        column_name,
        F.expr(
            f"try_to_timestamp({column_name}, '{date_format}')"
        ).cast("date")
    )




def to_timestamp_safe(df, column_name, timestamp_format):


    return df.withColumn(
        column_name,
        F.expr(
            f"try_to_timestamp({column_name}, '{timestamp_format}')"
        )
    )




def to_number_safe(df, column_name, data_type):


    return df.withColumn(
        column_name,
        F.expr(
            f"try_cast({column_name} AS {data_type})"
        )
    )




def add_validation(df, rules):


    rejection_reasons = [
        F.when(
            ~F.coalesce(condition, F.lit(False)),
            F.lit(reason)
        )
        for condition, reason in rules
    ]


    df = (
        df
        .withColumn(
            "validation_reason",
            F.concat_ws("; ", *rejection_reasons)
        )
        .withColumn(
            "record_status",
            F.when(
                F.col("validation_reason") == "",
                F.lit("VALID")
            ).otherwise(F.lit("REJECTED"))
        )
    )


    return df




def add_duplicate_rule(df, key_column):


    duplicate_window = (
        Window
        .partitionBy(key_column)
    )


    return df.withColumn(
        "duplicate_count",
        F.count("*").over(duplicate_window)
    )




def add_rejection_metadata(df):


    return (
        df
        .withColumn(
            "rejected_timestamp",
            F.current_timestamp()
        )
    )


# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) FROM banking.banking_schema.silver_customers;
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*) FROM banking.banking_schema.silver_loans;
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*) FROM banking.banking_schema.silver_repayments;
# MAGIC
# MAGIC
# MAGIC SELECT COUNT(*) FROM banking.banking_schema.silver_collections;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM banking.banking_schema.silver_customers_rejected;
# MAGIC
# MAGIC
# MAGIC SELECT * FROM banking.banking_schema.silver_loans_rejected;
# MAGIC
# MAGIC
# MAGIC SELECT * FROM banking.banking_schema.silver_repayments_rejected;
# MAGIC
# MAGIC
# MAGIC SELECT * FROM banking.banking_schema.silver_collections_rejected;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     validation_reason,
# MAGIC     COUNT(*) AS rejected_records
# MAGIC FROM banking.banking_schema.silver_repayments_rejected
# MAGIC GROUP BY validation_reason
# MAGIC ORDER BY rejected_records DESC;
# MAGIC

# COMMAND ----------

# DBTITLE 1,Reconcile repayments bronze vs silver counts
# MAGIC %sql
# MAGIC SELECT
# MAGIC     (SELECT COUNT(*) FROM banking.banking_schema.bronze_repayments)
# MAGIC         AS bronze_records,
# MAGIC
# MAGIC
# MAGIC     (SELECT COUNT(*) FROM banking.banking_schema.silver_repayments)
# MAGIC         AS valid_records,
# MAGIC
# MAGIC
# MAGIC     (SELECT COUNT(*) FROM banking.banking_schema.silver_repayments_rejected)
# MAGIC         AS rejected_records;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM banking.banking_schema.silver_customers_rejected;