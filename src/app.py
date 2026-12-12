
import streamlit as st
import pandas as pd
import plotly.express as px

from text_to_sql import generate_sql, explain_results
from database_engine import execute_query


# -------------------------------
# 1. PAGE SETTINGS
# -------------------------------

st.set_page_config(
    page_title="Text-to-SQL AI Agent",
    page_icon="🤖",
    layout="wide"
)


# -------------------------------
# 2. HELPER FUNCTIONS
# -------------------------------

def is_quota_error(error):

    error_message = str(error).upper()

    return (
        getattr(error, "code", None) == 429
        or "RESOURCE_EXHAUSTED" in error_message
        or "429" in error_message
    )


# -------------------------------
# 3. APPLICATION HEADING
# -------------------------------

st.title("🤖 Text-to-SQL AI Agent")

st.write(
    "Ask questions about your database using normal English."
)


# -------------------------------
# 4. CONVERSATION HISTORY
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -------------------------------
# 5. CHAT INPUT
# -------------------------------

question = st.chat_input(
    "Ask something about your database..."
)


# -------------------------------
# 6. PROCESS USER QUESTION
# -------------------------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    try:

        with st.spinner(
            "Generating SQL, querying database and preparing explanation..."
        ):

            # Generate SQL

            sql_query = generate_sql(question)

            # Execute SQL

            columns, results = execute_query(sql_query)

            # Create dataframe

            dataframe = pd.DataFrame(
                results,
                columns=columns
            )

            # Handle empty results

            if len(dataframe) == 0:

                explanation = (
                    "No matching records were found in the database."
                )

            else:

                # Generate AI explanation

                try:

                    explanation = explain_results(
                        question,
                        sql_query,
                        columns,
                        results
                    )

                except Exception as error:

                    if is_quota_error(error):

                        explanation = (
                            "The database query was successful, "
                            "but Gemini's API quota has been exhausted. "
                            "The AI explanation will be available "
                            "when your quota resets."
                        )

                    else:
                        raise

        # -------------------------------
        # 7. DISPLAY ASSISTANT RESPONSE
        # -------------------------------

        with st.chat_message("assistant"):

            st.subheader("Generated SQL")

            st.code(
                sql_query,
                language="sql"
            )

            st.subheader("Database Results")

            st.dataframe(
                dataframe,
                use_container_width=True
            )

            st.subheader("🤖 AI Explanation")

            st.write(explanation)

            # -------------------------------
            # 8. AUTOMATIC CHART SELECTION
            # -------------------------------

            if len(dataframe) > 0 and len(dataframe.columns) >= 2:

                st.subheader("Data Visualization")

                numeric_columns = dataframe.select_dtypes(
                    include="number"
                ).columns.tolist()

                categorical_columns = dataframe.select_dtypes(
                    exclude="number"
                ).columns.tolist()

                # CASE 1: Pie chart

                if (
                    "department" in dataframe.columns
                    and "student_count" in dataframe.columns
                ):

                    fig = px.pie(
                        dataframe,
                        names="department",
                        values="student_count",
                        title="Student Distribution by Department"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # CASE 2: Line chart

                elif numeric_columns and categorical_columns and any(
                    word in col.lower()
                    for col in categorical_columns
                    for word in ["date", "year", "month"]
                ):

                    x_column = next(
                        col for col in categorical_columns
                        if any(
                            word in col.lower()
                            for word in ["date", "year", "month"]
                        )
                    )

                    fig = px.line(
                        dataframe,
                        x=x_column,
                        y=numeric_columns[0],
                        markers=True,
                        title=f"{numeric_columns[0]} over {x_column}"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # CASE 3: Bar chart

                elif numeric_columns and categorical_columns:

                    fig = px.bar(
                        dataframe,
                        x=categorical_columns[0],
                        y=numeric_columns[0],
                        title=(
                            f"{numeric_columns[0]} by "
                            f"{categorical_columns[0]}"
                        ),
                        text=numeric_columns[0]
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # CASE 4: Histogram

                elif numeric_columns:

                    fig = px.histogram(
                        dataframe,
                        x=numeric_columns[0],
                        title=f"Distribution of {numeric_columns[0]}"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "No suitable numerical data available for a chart."
                    )

        # -------------------------------
        # 9. SAVE ASSISTANT RESPONSE
        # -------------------------------

        assistant_response = (
            f"**Generated SQL:**\n\n"
            f"```sql\n{sql_query}\n```\n\n"
            f"**Database Results:**\n\n"
            f"{dataframe.to_string(index=False)}\n\n"
            f"**AI Explanation:**\n\n"
            f"{explanation}"
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_response
        })


    # -------------------------------
    # 10. ERROR HANDLING
    # -------------------------------

    except Exception as error:

        if is_quota_error(error):

            error_message = (
                "⚠️ Gemini API quota exceeded. "
                "Your database query could not be generated. "
                "Please check your API quota and try again "
                "after it becomes available."
            )

        else:

            error_message = (
                "Something went wrong while processing your question."
            )

        with st.chat_message("assistant"):

            st.error(error_message)

            with st.expander("View technical error details"):

                st.code(str(error))

        st.session_state.messages.append({
            "role": "assistant",
            "content": error_message
        })
