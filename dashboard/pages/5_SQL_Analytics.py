import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="SQL Analytics",
    layout="wide"
)

@st.cache_resource
def get_connection():

    return sqlite3.connect(
        "data/credit_risk.db",
        check_same_thread=False
    )

conn = get_connection()

st.title(
    "SQL Analytics Dashboard"
)

query_options = {
    "Total Customers":
    """
    SELECT COUNT(*) AS total_customers
    FROM customers
    """,

    "Average Income":
    """
    SELECT AVG(AMT_INCOME_TOTAL) AS avg_income
    FROM customers
    """,

    "Top 10 Highest Credit Customers":
    """
    SELECT
        SK_ID_CURR,
        AMT_CREDIT
    FROM customers
    ORDER BY AMT_CREDIT DESC
    LIMIT 10
    """,

    "Average Credit By Gender":
    """
    SELECT
        CODE_GENDER,
        AVG(AMT_CREDIT) AS avg_credit
    FROM customers
    GROUP BY CODE_GENDER
    """,

    "Income Type Distribution":
    """
    SELECT
        NAME_INCOME_TYPE,
        COUNT(*) AS total
    FROM customers
    GROUP BY NAME_INCOME_TYPE
    ORDER BY total DESC
    """,

    "Housing Type Distribution":
    """
    SELECT
        NAME_HOUSING_TYPE,
        COUNT(*) AS total
    FROM customers
    GROUP BY NAME_HOUSING_TYPE
    ORDER BY total DESC
    """
}

selected_query = st.selectbox(
    "Select SQL Query",
    list(query_options.keys())
)

query = query_options[selected_query]

result = pd.read_sql(
    query,
    conn
)

st.subheader(
    "Query Result"
)

st.dataframe(
    result,
    use_container_width=True
)

st.subheader(
    "SQL Executed"
)

st.code(
    query,
    language="sql"
)