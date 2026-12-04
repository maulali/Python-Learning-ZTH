
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import psycopg2
import os


load_dotenv()


# 1. Connect LLM
model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)


# 2. Connect PostgreSQL
connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = connection.cursor()


# 3. Terminal chatbot
while True:

    question = input("\nAsk your database question: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    try:

        # 4. Create prompt
        prompt = f"""
        You are a PostgreSQL expert.

        Database table:

        employees(
            id,
            name,
            department,
            salary,
            city
        )

        Convert the user's question into a PostgreSQL SELECT query.

        Rules:
        1. Generate only SELECT queries.
        2. Use only the employees table.
        3. Never generate INSERT, UPDATE, DELETE, DROP or ALTER.
        4. Return only SQL query.
        5. Do not use markdown code blocks.

        User Question: {question}

        SQL Query:
        """

        # 5. Generate SQL using LLM
        result = model.invoke(prompt)

        sql_query = result.content.strip()

        print("\nGenerated SQL:")
        print(sql_query)

        # # 6. Basic SQL validation
        # clean_query = sql_query.rstrip(";").strip()

        # if not clean_query.upper().startswith("SELECT "):
        #     print("Only SELECT queries are allowed!")
        #     continue

        # if ";" in clean_query:
        #     print("Multiple SQL statements are not allowed!")
        #     continue

        # 7. Execute SQL on PostgreSQL
        
        # cursor.execute(clean_query)
        cursor.execute(sql_query)

        # 8. Fetch database records
        rows = cursor.fetchall()

        # 9. Display results
        print("\nDatabase Results:")

        for row in rows:
            print(row)

    except Exception as e:

        connection.rollback()
        print("Error:", e)


# 10. Close connection
cursor.close()
connection.close()
