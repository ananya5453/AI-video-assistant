import os
import tempfile

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Meeting Notes Assistant",
    page_icon="🎙️",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700&family=Source+Sans+3:wght@400;500;600&display=swap');

    :root {
        --paper: #F2F5F7;
        --card: #FFFFFF;
        --ink: #16242E;
        --muted: #5B6B77;
        --line: #D5DEE4;
        --accent: #1D6F8C;
        --accent-soft: #E1EFF4;
    }

    html, body, [class*="css"], .stApp {Ss
        font-family: 'Source Sans 3', sans-serif;
        color: var(--ink);
    }
    .stApp { background: var(--paper); }

    h1, h2, h3 {
        font-family: 'Bricolage Grotesque', sans-serif !important;
        letter-spacing: -0.01em;
        color: var(--ink);
    }

    .block-container { max-width: 1100px; padding-top: 2.5rem; }

    /* Intro */
    .intro h1 { font-size: 2.6rem; margin-bottom: 0.2rem; }
    .intro p { color: var(--muted); font-size: 1.1rem; max-width: 60ch; }

    /* Result title */
    .meeting-title {
        font-family: 'Bricolage Grotesque', sans-serif;
        font-size: 2.1rem;
        font-weight: 700;
        line-height: 1.15;
        margin: 0.5rem 0 1.25rem 0;
    }

    /* Content panels */
    .panel {
        background: var(--card);
        border: 1px solid var(--line);
        border-left: 4px solid var(--accent);
        border-radius: 6px;
        padding: 1.1rem 1.4rem;
        margin-bottom: 1rem;
    }
    .panel h3 { margin-top: 0; font-size: 1.15rem; }

    /* Buttons */
    .stButton > button, .stDownloadButton > button {
        background: var(--accent);
        color: #fff;
        border: none;
        border-radius: 6px;
        padding: 0.55rem 1.4rem;
        font-weight: 600;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        background: #165A73;
        color: #fff;
    }
    .stButton > button:focus-visible, .stDownloadButton > button:focus-visible {
        outline: 3px solid var(--accent-soft);
        outline-offset: 2px;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 1.5rem; border-bottom: 1px solid var(--line); }
    .stTabs [data-baseweb="tab"] { font-weight: 600; color: var(--muted); }
    .stTabs [aria-selected="true"] { color: var(--accent); }

    /* Transcript */
    .transcript {
        background: var(--card);
        border: 1px solid var(--line);
        border-radius: 6px;
        padding: 1.2rem 1.5rem;
        line-height: 1.7;
        max-height: 520px;
        overflow-y: auto;
        white-space: pre-wrap;
    }

    #MainMenu, footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
if "result" not in st.session_state:
    st.session_state.result = None
if "messages" not in st.session_state:
    st.session_state.messages = []


def reset():
    st.session_state.result = None
    st.session_state.messages = []


# ---------------------------------------------------------------------------
# Pipeline (same steps as the CLI, with progress reporting)
# ---------------------------------------------------------------------------
def run_pipeline(source: str, language: str, status) -> dict:
    status.update(label="Loading processing components…")
    from core.rag_engine import build_rag_chain
    from core.transcriber import transcribe_all
    from core.summarize import summarize, generate_title
    from core.extractor import (
        extract_action_items,
        extract_key_decisions,
        extract_questions,
    )
    from utlis.audio_processor import process_input

    status.update(label="Preparing audio…")
    chunks = process_input(source)

    status.update(label="Transcribing…")
    transcript = transcribe_all(chunks, language=language)

    status.update(label="Writing title and summary…")
    title = generate_title(transcript)
    summary = summarize(transcript)

    status.update(label="Finding action items, decisions and questions…")
    action_items = extract_action_items(transcript)
    decisions = extract_key_decisions(transcript)
    questions = extract_questions(transcript)

    status.update(label="Getting chat ready…")
    rag_chain = build_rag_chain(transcript)

    return {
        "title": title,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_items,
        "key_decisions": decisions,
        "open_questions": questions,
        "rag_chain": rag_chain,
    }


def build_markdown(r: dict) -> str:
    return (
        f"# {r['title']}\n\n"
        f"## Summary\n{r['summary']}\n\n"
        f"## Action items\n{r['action_items']}\n\n"
        f"## Key decisions\n{r['key_decisions']}\n\n"
        f"## Open questions\n{r['open_questions']}\n\n"
        f"## Transcript\n{r['transcript']}\n"
    )


def panel(heading: str, body) -> None:
    st.markdown(f'<div class="panel"><h3>{heading}</h3></div>', unsafe_allow_html=True)
    # Render body with normal markdown so lists and bold text display properly
    st.markdown(body if body else "_Nothing found._")


# ---------------------------------------------------------------------------
# Input screen
# ---------------------------------------------------------------------------
if st.session_state.result is None:
    st.markdown(
        """
        <div class="intro">
            <h1>Turn a recording into meeting notes</h1>
            <p>Add a YouTube link or an audio/video file. You'll get a summary,
            action items, decisions and open questions, and you can ask the
            recording questions afterwards.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([3, 1])
    with right:
        language = st.selectbox("Spoken language", ["english", "hinglish"])

    with left:
        tab_url, tab_file = st.tabs(["YouTube link", "Upload a file"])
        with tab_url:
            url = st.text_input(
                "YouTube URL",
                placeholder="https://www.youtube.com/watch?v=…",
                label_visibility="collapsed",
            )
        with tab_file:
            uploaded = st.file_uploader(
                "Audio or video file",
                type=["mp3", "wav", "m4a", "mp4", "mkv", "webm", "mov"],
                label_visibility="collapsed",
            )

    if st.button("Create notes"):
        source, tmp_path = None, None

        if uploaded is not None:
            suffix = os.path.splitext(uploaded.name)[1]
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(uploaded.getbuffer())
                tmp_path = tmp.name
            source = tmp_path
        elif url.strip():
            source = url.strip()

        if not source:
            st.warning("Add a YouTube link or upload a file first.")
        else:
            try:
                with st.status("Starting…", expanded=True) as status:
                    st.session_state.result = run_pipeline(source, language, status)
                    status.update(label="Notes are ready", state="complete", expanded=False)
                st.rerun()
            except Exception as e:
                st.error(f"Couldn't process this recording: {e}")
            finally:
                if tmp_path and os.path.exists(tmp_path):
                    os.remove(tmp_path)

# ---------------------------------------------------------------------------
# Results screen
# ---------------------------------------------------------------------------
else:
    r = st.session_state.result

    top_l, top_r = st.columns([4, 1])
    with top_r:
        st.button("New recording", on_click=reset)
    with top_l:
        st.markdown(f'<div class="meeting-title">{r["title"]}</div>', unsafe_allow_html=True)

    tab_notes, tab_transcript, tab_chat = st.tabs(["Notes", "Transcript", "Ask questions"])

    with tab_notes:
        panel("Summary", r["summary"])

        col_a, col_b = st.columns(2)
        with col_a:
            panel("Action items", r["action_items"])
            panel("Open questions", r["open_questions"])
        with col_b:
            panel("Key decisions", r["key_decisions"])

        st.download_button(
            "Download notes (.md)",
            data=build_markdown(r),
            file_name="meeting-notes.md",
            mime="text/markdown",
        )

    with tab_transcript:
        st.markdown(
            f'<div class="transcript">{r["transcript"]}</div>',
            unsafe_allow_html=True,
        )
        st.download_button(
            "Download transcript (.txt)",
            data=r["transcript"],
            file_name="transcript.txt",
            mime="text/plain",
        )

    with tab_chat:
        if not st.session_state.messages:
            st.caption("Try: “What did we decide about the deadline?” or “Who owns the follow-ups?”")

        for m in st.session_state.messages:
            with st.chat_message(m["role"]):
                st.markdown(m["content"])

        question = st.chat_input("Ask about this recording")
        if question:
            st.session_state.messages.append({"role": "user", "content": question})
            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):
                with st.spinner("Looking through the transcript…"):
                    try:
                        from core.rag_engine import ask_question

                        answer = ask_question(r["rag_chain"], question)
                    except Exception as e:
                        answer = f"Couldn't answer that: {e}"
                st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
