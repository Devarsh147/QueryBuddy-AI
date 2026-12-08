# import re
# import requests
# from config import OLLAMA_URL, MODEL_NAME


# def generate_sql(question):

#     prompt = f"""
#     You are QueryBuddy AI, a MySQL assistant.

#     Available table:
#     STUDENTS(
#         STUDENT_ID INT,
#         NAME VARCHAR(50),
#         DEPARTMENT VARCHAR(50),
#         MARKS INT
#     )

#     Rules:
#     - Generate exactly one SELECT query.
#     - Only read from the STUDENTS table.
#     - Do not use joins, subqueries, or multiple statements.
#     - Return only SQL without Markdown.

#     User question: {question}
#     """

#     response = requests.post(
#         OLLAMA_URL,
#         json={
#             "model": MODEL_NAME,
#             "prompt": prompt,
#             "stream": False
#         },
#         timeout=120
#     )

#     response.raise_for_status()

#     sql = response.json()["response"].strip()

#     sql = re.sub(
#         r"^```(?:sql)?\s*",
#         "",
#         sql,
#         flags=re.IGNORECASE
#     )

#     sql = re.sub(r"\s*```$", "", sql)

#     return sql.strip()


import re
import requests
from config import OLLAMA_URL, MODEL_NAME
from database.connection import get_database_schema


def generate_sql(question):

    schema_data = get_database_schema()

    if not schema_data:
        raise ValueError("No tables found in the database.")

    # Build schema dynamically
    schema = {}

    for column in schema_data:
        table_name = column["TABLE_NAME"]
        column_name = column["COLUMN_NAME"]
        data_type = column["DATA_TYPE"]

        if table_name not in schema:
            schema[table_name] = []

        schema[table_name].append(f"{column_name} {data_type}")

    schema_text = "\n".join(
        f"{table} ({', '.join(columns)})"
        for table, columns in schema.items()
    )

    # prompt = f"""
    # You are QueryBuddy AI, a MySQL assistant.

    # Available database schema:
    # {schema_text}

    # Rules:
    # - Generate exactly one SELECT query.
    # - Only use tables and columns from the provided schema.
    # - Do not use joins, subqueries, or multiple statements.
    # - Return only SQL without Markdown.

    # User question: {question}
    # """

    prompt = f"""
You are QueryBuddy AI, an expert MySQL query generator.

DATABASE SCHEMA:
{schema_text}

YOUR TASK:
Convert the user's natural-language question into a valid MySQL query.

RULES:
1. Generate exactly one SELECT query.
2. Use only existing tables and columns from the provided schema.
3. Use appropriate WHERE, ORDER BY, GROUP BY and aggregate functions.
4. Use LIMIT when the user requests a specific number of records.
5. Handle comparisons, sorting and filtering accurately.
6. Use correct MySQL syntax.
7. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or other modification commands.
8. Do not invent table or column names.
9. Return only the SQL query without Markdown or explanations.
10. For average calculations, use AVG(column).
11. For counting records, use COUNT(*).
12. For department-wise calculations, use GROUP BY DEPARTMENT.
13. When using aggregate functions with other columns, apply GROUP BY correctly.
14. Only answer questions related to the available database.
15. If the question is unrelated to the database, return exactly:
    UNSUPPORTED
16. Never generate a default SQL query when the question is unrelated.
17. Do not assume the user's intention or invent missing information.

USER QUESTION:
{question}

SQL QUERY:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    sql = response.json()["response"].strip()

    sql = re.sub(
        r"^```(?:sql)?\s*",
        "",
        sql,
        flags=re.IGNORECASE
    )

    sql = re.sub(r"\s*```$", "", sql)

    return sql.strip()