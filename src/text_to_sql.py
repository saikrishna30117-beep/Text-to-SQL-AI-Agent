
from database_engine import execute_query
import os
import time
from google.genai import errors
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from schema_reader import get_schema

# Find project folder
current_file = Path(__file__)
project_folder = current_file.parent.parent

# Load Gemini API key
load_dotenv(project_folder / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)


# Generate SQL from user's question
def generate_sql(question):

    # Get database structure
    database_schema = get_schema()

    prompt = f"""
    You are an expert SQLite SQL assistant.

    DATABASE SCHEMA:
    {database_schema}

    USER QUESTION:
    {question}

    INSTRUCTIONS:
    1. Generate exactly one SQLite SELECT query.
    2. Use only existing tables and columns.
    3. Never generate INSERT, UPDATE, DELETE or DROP.
    4. Return only SQL code without Markdown formatting.
    """

    # Try Gemini up to 3 times
    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt
            )

            return response.text.strip()

        except errors.APIError as error:

            if error.code == 503 and attempt < 2:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Gemini is busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise


# Explain database results using Gemini
def explain_results(question, sql_query, columns, results):

    prompt = f"""
    You are a helpful data analyst.

    USER QUESTION:
    {question}

    SQL QUERY:
    {sql_query}

    DATABASE COLUMNS:
    {columns}

    DATABASE RESULTS:
    {results}

    Explain what these results mean in simple English.

    INSTRUCTIONS:
    1. Summarize what the results show.
    2. Mention important numbers.
    3. Highlight interesting patterns if present.
    4. Keep the explanation short and clear.
    5. Never invent information.
    6. Base your explanation only on the supplied results.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    return response.text.strip()


# Test the complete Text-to-SQL Agent
if __name__ == "__main__":

    # Get question from user
    user_question = input(
        "\nAsk a question about your database: "
    )

    try:
        # Generate SQL using Gemini
        sql_query = generate_sql(user_question)

        print("\nGENERATED SQL:")
        print(sql_query)

        # Execute generated SQL
        columns, results = execute_query(sql_query)

        print("\nDATABASE RESULTS:")
        print(columns)

        for row in results:
            print(row)

        # Generate AI explanation
        explanation = explain_results(
            user_question,
            sql_query,
            columns,
            results
        )

        print("\nAI EXPLANATION:")
        print(explanation)

    except Exception as error:
        print("\nERROR:", error)
