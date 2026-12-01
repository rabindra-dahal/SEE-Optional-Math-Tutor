# SEE Optional Mathematics Tutor (FastAPI + Streamlit)

A local web interface for the **[SEE Optional Mathematics Tutor (`rabindra-dahal/see-opt-math-qwen3-1.7b-gguf`)](https://huggingface.co/rabindra-dahal/see-opt-math-qwen3-1.7b-gguf)**, a fine-tuned Qwen3-1.7B model built for Grade 10 Optional Mathematics students in Nepal preparing for the SEE exam.

This app uses **LM Studio** to run the model locally, **FastAPI** to stream responses, and **Streamlit** for the chat interface with live LaTeX math rendering.

---

## Features

- **Offline Local Inference:** Runs completely offline using LM Studio (`Q4_K_M` GGUF, ~1.11 GB).
- **Real-Time Streaming:** Streams token-by-token responses from LM Studio through FastAPI to Streamlit.
- **LaTeX Math Rendering:** Automatically converts `\[...\]` and `\(...\)` delimiters to `$$...$$` and `$...$` so equations display cleanly.
- **CDC Curriculum Aligned:** Configured with the Grade 10 Optional Mathematics (CDC Nepal) system prompt and sample SEE questions.

---

## Project Structure

```text
see-math-tutor/
├── backend.py          # FastAPI server connecting to LM Studio
├── frontend.py         # Streamlit chat interface with streaming & LaTeX support
├── requirements.txt    # Python dependencies
└── README.md
```

---

## Prerequisites

1. **Python 3.10+**
2. **LM Studio** installed on your PC

---

## Setup & Installation

### 1. Load the Model in LM Studio
1. Open **LM Studio** and search for `rabindra-dahal/see-opt-math-qwen3-1.7b-gguf`.
2. Download `unsloth.Q4_K_M.gguf`.
3. Open the **Developer (Local Server)** tab, load the model, and click **Start Server** (default port `1234`).
   - *Note: Update `base_url` in `backend.py` to match your LM Studio server address (e.g., `http://127.0.0` or `http://192.168.18`).*

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

---

## Running the Application

With LM Studio's server running, open two terminals in your project folder:

**Terminal 1 — Start FastAPI Backend:**
```bash
uvicorn backend:app --host 127.0.0.1 --port 8000
```

**Terminal 2 — Start Streamlit Frontend:**
```bash
streamlit run frontend.py
```

Open the local URL shown by Streamlit (usually `http://localhost:8501`) in your browser to start asking questions.

---

## Model Credits & License

- **Model:** [rabindra-dahal/see-opt-math-qwen3-1.7b-gguf](https://huggingface.co/rabindra-dahal/see-opt-math-qwen3-1.7b-gguf) (Apache 2.0 License)
- **Disclaimer:** Always verify final exam calculations against official CDC Nepal textbooks or with a teacher.

