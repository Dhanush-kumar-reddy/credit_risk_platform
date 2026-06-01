import streamlit as st
import pandas as pd
import os

from dotenv import load_dotenv

import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]

if str(project_root) not in sys.path:
    sys.path.append(str(project_root))

from src.talk_to_data.nl_to_sql import (
    generate_sql
)

from src.talk_to_data.query_runner import (
    run_query
)

from src.utils.config import (
    DATABASE_PATH
)

load_dotenv()

st.set_page_config(
    page_title="Talk To Data",
    layout="wide"
)

st.title(
    "Talk To Data"
)

st.write(
    "Ask questions in natural language and get SQL results."
)

question = st.text_input(
    "Ask a Question",
    placeholder="Show top 10 highest income customers"
)

if st.button("Run Query"):

    api_key = os.getenv(
        "OPENAI_API_KEY"
    )

    if not api_key:

        st.error(
            "OPENAI_API_KEY not found in .env"
        )

        st.stop()

    try:

        sql = generate_sql(
            question,
            api_key
        )
    

        st.subheader(
            "Generated SQL"
        )

        st.code(
            sql,
            language="sql"
        )

        result = run_query(
            DATABASE_PATH,
            sql
        )

        st.subheader(
            "Results"
        )

        st.dataframe(
            result,
            use_container_width=True
        )

        st.success(
            f"{len(result)} rows returned"
        )

    except Exception as e:

        st.error(
            str(e)
        )