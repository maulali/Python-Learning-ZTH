
import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import psycopg2
import os
import pandas as pd


load_dotenv()


# Page configuration
st.set_page_config(
    page_title="AI Database Assistant",
    page_icon="🤖",
    layout="centered"
)


# Initialize LLM
@st.cache_resource
def get_model():
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )


model = get_model()


# Database connection
def get_connection():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection


# Generate SQL
def generate_sql(question):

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
    If user questions related postgres database then 
    Convert the user's question into a PostgreSQL SELECT query.
    Else give normal answers

    Rules:
    1. Generate only SELECT queries.
    2. Use only the employees table.
    3. Never generate INSERT, UPDATE, DELETE, DROP or ALTER.
    4. Return only SQL query.
    5. Do not use markdown code blocks.

    User Question: {question}

    SQL Query:
    """

    result = model.invoke(prompt)

    return result.content.strip()


# Execute SQL
def execute_sql(sql_query):

    query = sql_query.strip().rstrip(";").strip()

    # Basic validation
    if not query.upper().startswith("SELECT "):
        raise ValueError("Only SELECT queries are allowed!")

    if ";" in query:
        raise ValueError("Multiple SQL queries are not allowed!")

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(query)

        rows = cursor.fetchall()

        columns = [desc[0] for desc in cursor.description]

        return columns, rows

    finally:
        cursor.close()
        connection.close()


# Frontend
st.title("🤖 AI Database Assistant")

st.caption("Ask questions about your PostgreSQL database in simple English.")

st.divider()


# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if "sql" in message:
            st.code(message["sql"], language="sql")

        if "data" in message:
            st.dataframe(message["data"], use_container_width=True)


# Chat input
question = st.chat_input("Ask something about your employees...")


if question:

    # Display user question
    with st.chat_message("user"):
        st.markdown(question)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    try:

        with st.chat_message("assistant"):

            with st.spinner("Generating SQL..."):

                sql_query = generate_sql(question)

            st.markdown("### Generated SQL")
            st.code(sql_query, language="sql")

            with st.spinner("Fetching database records..."):

                columns, rows = execute_sql(sql_query)

            # Convert records into DataFrame
            df = pd.DataFrame(rows, columns=columns)

            st.markdown("### Database Results")

            st.dataframe(
                df,
                use_container_width=True
            )

            st.success(f"Found {len(rows)} records.")

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"Found {len(rows)} records.",
                "sql": sql_query,
                "data": df
            })

    except Exception as e:

        st.error(f"Error: {e}")

        st.session_state.messages.append({
            "role": "assistant",
            "content": f"Error: {e}"
        })
