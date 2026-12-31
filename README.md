# IGS Dashboard

A census tract dashboard built with FastAPI, SQLite, and Streamlit. The API provides authenticated access to tract scores, and the dashboard displays the data in a table and scatter plot.

## Setup
1. Create a virtual environment: `python -m venv .venv`
2. Activate it: `.venv\Scripts\activate` (Mac: `source .venv/bin/activate`)
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in the values.

## Running the FastAPI server and Streamlit application
```bash
cd igs-dashboard
uvicorn main:app --reload --port 8000

# In another terminal, run:
streamlit run dashboard.py
```
