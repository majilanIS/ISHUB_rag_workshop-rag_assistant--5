# RAG Assistant

This project is a Retrieval-Augmented Generation (RAG) assistant with a FastAPI backend and a Streamlit frontend.

## Project Structure

- `app.py` — FastAPI backend (API endpoints for file upload, question answering, and history)
- `chat.py` — Streamlit frontend (user interface for uploading PDFs and asking questions)
- `requirements.txt` — Python dependencies
- `chroma_db/` — Vector database directory

## How to Run

### 1. Install Dependencies

Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
```

Install required packages:

```bash
pip install -r requirements.txt
```

### 2. Start the FastAPI Backend

Run the backend server (make sure no other server is running on port 8000):

```bash
uvicorn app:app --reload
```

- The API docs will be available at: http://127.0.0.1:8000/docs

### 3. Start the Streamlit Frontend

In a new terminal (with the virtual environment activated):

```bash
streamlit run chat.py
```

- The frontend will open in your browser (usually at http://localhost:8501)

## Main Features

- **Upload PDF:** Upload a PDF file to the backend for processing and embedding.
- **Ask Questions:** Enter questions related to the uploaded document and get answers based on the document content.
- **Show History:** View the history of questions and answers from the last 7 days.

## Troubleshooting

- Ensure only the FastAPI backend is running on port 8000 (do not run Django or any other server on the same port).
- If you see a 404 error or Django page, stop the Django server and restart FastAPI with `uvicorn app:app --reload`.
- Use the API docs at http://127.0.0.1:8000/docs to test endpoints directly.

---
