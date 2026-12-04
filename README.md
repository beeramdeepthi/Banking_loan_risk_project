# 🏦 Loan Portfolio & Repayment Risk Analytics

## Project Overview

Loan Portfolio & Repayment Risk Analytics is a data engineering and analytics project developed using Databricks. The project focuses on analyzing banking data to understand loan distribution, repayment behavior, outstanding amounts, overdue risks, and collection performance.

The main objective is to transform raw banking datasets into structured and meaningful information that helps monitor loan portfolio performance and identify potential repayment risks.

## Project Objectives

- Analyze loan portfolio and disbursement trends.
- Monitor EMI repayment performance.
- Identify overdue loans and outstanding amounts.
- Analyze repayment patterns across branches and loan types.
- Evaluate collection efficiency and agent performance.
- Generate meaningful business insights through data analytics.

## Technologies Used

- Databricks
- Python
- PySpark
- Databricks SQL
- Lakeflow Spark Declarative Pipelines
- Databricks Workflows
- Databricks AI/BI Dashboard
- Medallion Architecture

## 📂 Dataset Description

The project uses four CSV datasets:

| Dataset | Description |
|---|---|
| Customers | Customer details and credit information |
| Loans | Loan details, loan amounts, types, and status |
| Repayments | EMI due dates, payment dates, and repayment details |
| Collections | Collection activities, agent details, and contact outcomes |

## 🔄 Data Engineering Workflow

The project follows the Medallion Architecture to process banking data through three layers.

**Bronze Layer**
- Ingested the four source CSV datasets into Databricks.
- Stored the original records for further processing.

**Silver Layer**
- Performed data cleaning and standardization.
- Handled missing values and duplicate records.
- Validated dates, amounts, and repayment information.
- Separated valid and rejected records.

**Gold Layer**
- Created aggregated analytical tables.
- Prepared data for loan portfolio, repayment, overdue, and collection analysis.
- Used the Gold tables as the source for reporting and visualization.

**End-to-End Workflow:**

`CSV Files → Bronze → Silver → Gold → Lakeflow Pipeline → Databricks Workflows → AI/BI Dashboard`

## 📊 Analytics & Business Insights

The project analyzes important banking metrics, including:

- Total loans and total disbursed amount.
- Active, closed, and defaulted loans.
- EMI repayment status and on-time repayment rate.
- Collection efficiency and outstanding amount.
- Overdue loans and overdue aging categories.
- Outstanding amounts by branch and loan type.
- Overdue amounts by customer credit band.
- Collection agent performance and resolution rate.

## 📈 Key Results

Based on the supplied dataset, the analysis produced the following results:

| Metric | Result |
|---|---:|
| Valid Loans | 640 |
| Total Disbursed Amount | 827,555,000 |
| Total EMIs Due | 4,162 |
| On-time Repayment Rate | 73.62% |
| Collection Efficiency | 86.59% |
| Outstanding Amount | 18,093,456.01 |
| Overdue Loans | 254 |
| Overdue Amount (90+ Days) | 13,849,983.58 |
| Collection Contacts | 479 |

### Key Observations

- The overall on-time repayment rate is 73.62%.
- Collection efficiency reached 86.59%.
- Kolkata recorded the highest outstanding amount among the identified branches.
- Business loans had the highest outstanding amount among the identified loan types.
- Overdue amounts for more than 90 days represented 76.55% of the total overdue amount.
- Collection agent A09 recorded the highest resolution rate at 40.82%.

## 🗂️ Gold Layer Tables

The project created four analytical tables:

| Table Name | Purpose |
|---|---|
| `gold_portfolio_summary` | Loan portfolio and disbursement analysis |
| `gold_repayment_performance` | EMI repayment and collection analysis |
| `gold_overdue_aging` | Overdue amount and aging analysis |
| `gold_collection_performance` | Collection agent performance analysis |

.

## 📚 Learning Outcomes

Through this project, I gained hands-on experience in:

- Data ingestion and transformation using Databricks.
- Implementing Medallion Architecture.
- Data cleaning, validation, and quality checks.
- Writing SQL queries and PySpark transformations.
- Creating analytical tables using the Gold layer.
- Building and orchestrating data pipelines.
- Developing interactive dashboards.
- Analyzing business metrics and identifying useful insights.

## 🏁 Conclusion

This project demonstrates an end-to-end approach to processing and analyzing banking data using Databricks. It combines data engineering, SQL analysis, pipeline orchestration, and data visualization to provide insights into loan portfolio performance, repayment behavior, overdue risks, and collection activities.

