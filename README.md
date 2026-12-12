# 🤖 Text-to-SQL AI Agent

An AI-powered application that converts natural language questions into SQL queries using Google's Gemini API and retrieves information from an SQLite database.

Instead of writing SQL manually, users can ask questions in plain English and receive database results, AI-generated explanations, and automatic data visualizations.

## 🚀 Features

- **Natural Language to SQL:** Converts English questions into SQLite SELECT queries.
- **Gemini AI Integration:** Uses Google's Gemini API for SQL generation and result explanations.
- **Database Query Execution:** Retrieves data from an SQLite database.
- **Interactive Chat Interface:** Built using Streamlit.
- **Automatic Data Visualization:** Generates charts using Plotly.
- **AI-Powered Explanations:** Explains query results in simple English.
- **Read-Only Query Protection:** Restricts database execution to read-only operations.
- **Error Handling:** Handles empty results and API quota errors.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Google Gemini API | AI-powered SQL generation |
| SQLite | Database |
| Streamlit | User interface |
| Pandas | Data processing |
| Plotly | Data visualization |

## 📂 Project Structure

```text
Text-to-SQL-AI-Agent/
│
├── database/
│   ├── company.db
│   └── create_database.py
│
├── src/
│   ├── app.py
│   ├── database_engine.py
│   ├── gemini_engine.py
│   ├── schema_reader.py
│   ├── test_database.py
│   └── text_to_sql.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/saikrishna30117-beep/Text-to-SQL-AI-Agent.git
```

### 2. Navigate into the project

```bash
cd Text-to-SQL-AI-Agent
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment (Windows)

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure your Gemini API key

Create a `.env` file in the project root directory.

Add your API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 7. Run the application

```bash
streamlit run src/app.py
```

The application will open in your browser.

## 💡 Example Questions

Try asking questions such as:

- Show all students.
- Find students who scored above 85.
- Count the number of students in each department.
- Find the average marks of students.
- Show employees earning more than 50000.

## 📊 How It Works

1. User enters a question in natural language.
2. Gemini AI analyzes the question and generates an SQL query.
3. The query is checked and executed against the SQLite database.
4. Results are displayed in the Streamlit interface.
5. Gemini generates a simple explanation of the results.
6. Plotly automatically creates a suitable visualization when possible.

## 🔐 Security

The application uses read-only database access and restricts generated queries to SELECT operations. Keep your API key private and never commit your `.env` file.

## 🎯 Project Goal

This project was developed as a hands-on learning project to explore:

- Large Language Models (LLMs)
- Prompt Engineering
- Natural Language Processing
- SQL Query Generation
- Database Integration
- AI Application Development

---

**Developed using Python, Gemini API, SQLite and Streamlit.**