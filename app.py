# import re
# from flask import Flask, render_template, requestimport requests
import re
from flask import Flask, render_template, request, jsonify
import requests
import mysql.connector
from database.connection import get_connection, test_connection
from ai.sql_generator import generate_sql
import sqlglot
from sqlglot import exp

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

def validate_sql(sql):
    sql = sql.strip()

    # Reject comments
    if re.search(r"--|/\*|#", sql):
        raise ValueError("SQL comments are not allowed.")

    try:
        parsed = sqlglot.parse(sql, read="mysql")
    except Exception:
        raise ValueError("Invalid SQL syntax.")

    # Only one SQL statement
    if len(parsed) != 1 or parsed[0] is None:
        raise ValueError("Multiple SQL statements are not allowed.")

    query = parsed[0]

    # Only SELECT queries
    if not isinstance(query, exp.Select):
        raise ValueError("Only SELECT queries are permitted.")

    # Reject joins, subqueries, unions and CTEs
    forbidden_nodes = (
        exp.Join,
        exp.Subquery,
        exp.Union,
        exp.With,
        exp.Lock
    )

    for node in query.walk():
        if isinstance(node, forbidden_nodes):
            raise ValueError("Unsupported SQL operation.")

    # Only access STUDENTS table
    tables = list(query.find_all(exp.Table))

    if len(tables) != 1 or tables[0].name.upper() != "STUDENTS":
        raise ValueError("Only the STUDENTS table is permitted.")

    # Allowed columns
    allowed_columns = {
        "STUDENT_ID", "NAME", "DEPARTMENT", "MARKS"
    }

    for column in query.find_all(exp.Column):
        if column.name.upper() not in allowed_columns:
            raise ValueError("Unsupported column detected.")

        if column.table and column.table.upper() != "STUDENTS":
            raise ValueError("Unsupported table reference.")

    # Only approved aggregate functions
    allowed_functions = {"COUNT", "AVG", "SUM", "MIN", "MAX"}

    for function in query.find_all(exp.Func):
        if function.sql_name().upper() not in allowed_functions:
            raise ValueError("Unsupported SQL function.")

    # Apply result limit
    limit = query.args.get("limit")

    if limit is None:
        sql += " LIMIT 100"
    else:
        limit_value = limit.expression

        if not isinstance(limit_value, exp.Literal) or limit_value.is_string:
            raise ValueError("Invalid result limit.")

        try:
            if int(limit_value.this) > 100:
                raise ValueError("Maximum result limit is 100.")
        except ValueError:
            raise ValueError("Invalid result limit.")

    return sql


# Execute validated SQL
def execute_sql(sql):
    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute(sql)

        columns = [item[0] for item in cursor.description]
        rows = cursor.fetchall()

        return columns, rows

    finally:
        connection.close()


# Homepage
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/test-connection", methods=["POST"])
def test_database_connection():

    try:
        db_config = {
            "host": request.form.get("host", "").strip(),
            "port": int(request.form.get("port", 3306)),
            "user": request.form.get("user", "").strip(),
            "password": request.form.get("password", ""),
            "database": request.form.get("database", "").strip()
        }

        if not all([
            db_config["host"],
            db_config["user"],
            db_config["database"]
        ]):
            return jsonify({
                "success": False,
                "message": "Please fill in all required fields."
            }), 400

        test_connection(db_config)

        return jsonify({
            "success": True,
            "message": "Database connected successfully!"
        })

    except ValueError:
        return jsonify({
            "success": False,
            "message": "Invalid port number."
        }), 400

    except mysql.connector.Error:
        return jsonify({
            "success": False,
            "message": "Database connection failed. Check your credentials."
        }), 400


# Process a question from the browser
@app.route("/query", methods=["POST"])
def query():
    question = request.form.get("question", "").strip()

    if not question or len(question) > 500:
        return render_template(
            "index.html",
            error="Please enter a question of up to 500 characters."
        ), 400

    sql = None

    try:
        sql = generate_sql(question)
        safe_sql = validate_sql(sql)

        columns, rows = execute_sql(safe_sql)

        return render_template(
            "index.html",
            question=question,
            sql=safe_sql,
            columns=columns,
            rows=rows
        )

    except ValueError as error:
        return render_template(
            "index.html",
            question=question,
            sql=sql,
            error=str(error)
        )

    except requests.RequestException:
        return render_template(
            "index.html",
            question=question,
            error="Could not connect to the local AI. Check that Ollama is running."
        )

    except mysql.connector.Error:
        app.logger.exception("Database operation failed")

        return render_template(
            "index.html",
            question=question,
            sql=sql,
            error="A database error occurred. Check your MySQL connection."
        )


if __name__ == "__main__":
    app.run(debug=False)