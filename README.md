# QueryBuddy-AI 🤖

### AI-Powered Natural Language to SQL Generator

QueryBuddy-AI is a web-based application that converts natural-language questions into SQL queries using a locally running AI model. It allows users to interact with their MySQL database without manually writing SQL.

## 🚀 Features

- **Natural Language to SQL:** Convert everyday questions into SQL queries.
- **Local AI Integration:** Uses Ollama with the Llama 3.2 model.
- **Dynamic Schema Detection:** Automatically retrieves database tables and columns.
- **SQL Validation:** Uses SQLGlot to parse and validate generated queries.
- **Query Execution:** Executes validated SQL queries on MySQL.
- **Database Connection Testing:** Test MySQL connection credentials through the interface.
- **Aggregate Functions:** Supports COUNT, AVG, SUM, MIN and MAX.
- **GROUP BY Support:** Generate grouped SQL queries.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database |
| Ollama | Local AI model execution |
| Llama 3.2 | SQL generation |
| SQLGlot | SQL parsing and validation |
| HTML & CSS | Frontend |
| JavaScript | Frontend functionality |

## 📂 Project Structure

```text
QueryBuddy-AI/
│
├── ai/
│   └── sql_generator.py
│
├── database/
│   ├── __init__.py
│   └── connection.py
│
├── templates/
│   └── index.html
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Devarsh147/QueryBuddy-AI.git
cd QueryBuddy-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and configure Ollama

Download Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running before starting the application.

### 5. Configure MySQL

Create a MySQL database named:

```sql
CREATE DATABASE QUERY_BUDDY_BD;
```

Create the `STUDENTS` table:

```sql
USE QUERY_BUDDY_BD;

CREATE TABLE STUDENTS (
    STUDENT_ID INT PRIMARY KEY,
    NAME VARCHAR(50),
    DEPARTMENT VARCHAR(50),
    MARKS INT
);
```

Add your own sample student records.

### 6. Configure environment variables

Create a `.env` file in the project root:

```env
QUERYBUDDY_DB_PASSWORD=your_mysql_password
```

Use your own MySQL password. Never upload this file to GitHub.

### 7. Run the application

```bash
python app.py
```

Open the local Flask address shown in your terminal, usually:

```text
http://127.0.0.1:5000/
```

## 💡 Example Questions

Try asking QueryBuddy:

- Show all students.
- Find students who scored above 75.
- Calculate the average marks.
- Count students in each department.
- Show the top 3 students by marks.
- Find the student with the highest marks.

## 🔒 Security

QueryBuddy-AI includes SQL parsing and validation using SQLGlot.

Current restrictions include:
- SELECT-only queries.
- Restricted table and column access.
- Blocking multiple SQL statements.
- Blocking unsupported SQL operations.
- Limiting query results.

**Note:** This is an educational portfolio project. Its SQL validation is not a complete production-grade security boundary. Use a read-only database account and additional security controls before exposing it publicly.

## 🎯 Project Objective

The objective of QueryBuddy-AI is to explore how Large Language Models can simplify database interaction by translating natural-language questions into executable SQL queries.

## 👨‍💻 Developer

**Devarsh Parshuramkar**

GitHub: https://github.com/Devarsh147

---

*Built as a hands-on project exploring Python, databases, local AI models and natural-language processing.*