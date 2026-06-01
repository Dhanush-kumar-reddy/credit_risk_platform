import sqlite3
import pandas as pd


def run_query(
    db_path,
    sql
):

    conn = sqlite3.connect(
        db_path
    )

    result = pd.read_sql(
        sql,
        conn
    )

    conn.close()

    return result