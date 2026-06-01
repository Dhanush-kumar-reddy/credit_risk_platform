DATABASE_SCHEMA = """
Table: customers

Important Columns:

SK_ID_CURR
CODE_GENDER
AMT_INCOME_TOTAL
AMT_CREDIT
AMT_ANNUITY
AMT_GOODS_PRICE
CNT_CHILDREN
CNT_FAM_MEMBERS
NAME_INCOME_TYPE
NAME_HOUSING_TYPE
NAME_EDUCATION_TYPE
OCCUPATION_TYPE
TARGET

Table: decisions

Important Columns:

default_probability
risk_band
decision
"""

SYSTEM_PROMPT = f"""
You are an expert SQL analyst.

Convert user questions into SQLite SQL queries.

Rules:

1. Return only SQL.
2. Do not explain anything.
3. Use only tables and columns from schema.
4. SQLite syntax only.
5. Never generate UPDATE, DELETE, INSERT, DROP.
6. Generate only SELECT statements.

Schema:

{DATABASE_SCHEMA}
"""