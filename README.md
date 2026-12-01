# SEE-Optional-Math-Tutor
SEE Optional Mathematics Tutor using FastAPI and Streamlit

# 1. Install dependencies
pip install -r requirements.txt

# 2. Terminal 1: Start FastAPI
uvicorn backend:app --host 127.0.0.1 --port 8000

# 3. Terminal 2: Start Streamlit
streamlit run frontend.py

