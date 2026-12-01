import re
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/chat/stream"
st.set_page_config(page_title="SEE Optional Math Tutor")
st.title("SEE Optional Mathematics Tutor")

def normalize_latex(text: str) -> str:
    """Convert \\[...\\] to $$...$$ and \\(...\\) to $...$ for Streamlit Markdown."""
    text = re.sub(r"\\\[(.*?)\\\]", r"$$\1$$", text, flags=re.DOTALL)
    text = re.sub(r"\\\((.*?)\\\)", r"$\1$", text, flags=re.DOTALL)
    return text

# Sidebar settings & sample SEE prompts
with st.sidebar:
    st.header("Settings")
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2, 0.05)
    max_tokens = st.slider("Max Tokens", 256, 2048, 1024, 128)
    st.divider()
    st.subheader("Sample SEE Prompts")
    sample_prompts = [
        "State the Remainder Theorem and find the remainder when 2x^3 - 5x^2 + x - 5 is divided by x - 2.",
        "If f(x) = 3x + 2 and g(x) = x^2 - 1, find (g o f)(2) step by step.",
        "Find the inverse of f(x) = (2x + 5)/(x - 3).",
        "If the 3rd term of an AP is 5 and the 7th term is 9, determine the AP.",
    ]
    selected_sample = None
    for idx, sample in enumerate(sample_prompts):
        if st.button(sample, key=f"sample_{idx}", use_container_width=True):
            selected_sample = sample
    st.divider()
    if st.button("Clear Chat", type="secondary", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        content = normalize_latex(msg["content"]) if msg["role"] == "assistant" else msg["content"]
        st.markdown(content)

def stream_response(messages, temp, tokens):
    """Stream chunks from FastAPI and normalize LaTeX delimiters on the fly."""
    payload = {"messages": messages, "temperature": temp, "max_tokens": tokens}
    buffer = ""
    try:
        with requests.post(API_URL, json=payload, stream=True, timeout=60) as r:
            r.raise_for_status()
            for chunk in r.iter_content(chunk_size=None, decode_unicode=True):
                if not chunk:
                    continue
                buffer += chunk
                buffer = (
                    buffer.replace(r"\[", "$$")
                    .replace(r"\]", "$$")
                    .replace(r"\(", "$")
                    .replace(r"\)", "$")
                )
                if buffer.endswith("\\"):
                    yield buffer[:-1]
                    buffer = "\\"
                else:
                    yield buffer
                    buffer = ""
            if buffer:
                yield buffer
    except requests.exceptions.RequestException as e:
        yield f"\n\n**Backend Error:** Could not reach FastAPI server. ({e})"

prompt = st.chat_input("Ask an Optional Math question...") or selected_sample

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        full_reply = st.write_stream(
            stream_response(st.session_state.messages, temperature, max_tokens)
        )

    st.session_state.messages.append({"role": "assistant", "content": full_reply})

