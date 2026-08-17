
import os
import re
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv

from pipeline import run_research_pipeline

load_dotenv()

st.set_page_config(
    page_title="Researchy · AI Research Workspace",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# Helpers
# -----------------------------------------------------------------------------
STAGES = [
    ("search", "01", "Search Agent", "Finds current, relevant web sources"),
    ("scrape", "02", "Reader Agent", "Reads and extracts evidence from a source"),
    ("write", "03", "Writer Chain", "Turns evidence into a structured report"),
    ("critique", "04", "Critic Chain", "Reviews quality, clarity and evidence"),
]

def extract_score(text: str):
    if not text:
        return None
    m = re.search(r"Score:\s*([0-9]+(?:\.[0-9]+)?)\s*/\s*10", text, re.I)
    return m.group(1) if m else None


if "result" not in st.session_state:
    st.session_state.result = None

if "history" not in st.session_state:
    st.session_state.history = []

if "topic_input" not in st.session_state:
    st.session_state.topic_input = ""

if "pending_topic" in st.session_state:
    st.session_state.topic_input = st.session_state.pop("pending_topic")


# -----------------------------------------------------------------------------
# Design system
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500;600&display=swap');

    :root {
        --bg: #0d0f13;
        --surface: #14171d;
        --surface-2: #181c23;
        --surface-3: #1c2129;
        --border: #252b35;
        --border-soft: #20252e;
        --text: #f5f7fa;
        --muted: #969eaa;
        --muted-2: #666e7a;
        --accent: #ff6b00;
        --accent-2: #ff8733;
        --accent-soft: rgba(255,107,0,.10);
        --green: #4fd18b;
        --red: #ff6b6b;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(900px 500px at 50% -240px, rgba(255,107,0,.11), transparent 70%),
            var(--bg);
        color: var(--text);
    }

    #MainMenu, footer, header[data-testid="stHeader"] {
        visibility: hidden;
        height: 0;
    }

    section[data-testid="stSidebar"] {
        display: none;
    }

    .main .block-container,
    .block-container {
        max-width: 1180px;
        padding-top: 2.4rem;
        padding-bottom: 3rem;
    }

    /* topbar */
    .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 3.8rem;
    }

    .brand {
        display:flex;
        align-items:center;
        gap:.7rem;
    }

    .brand-mark {
        width:34px;
        height:34px;
        border-radius:10px;
        display:flex;
        align-items:center;
        justify-content:center;
        color:#101217;
        background:linear-gradient(135deg,var(--accent-2),var(--accent));
        font-weight:800;
        box-shadow:0 8px 28px rgba(255,107,0,.18);
    }

    .brand-name {
        color:var(--text);
        font-size:.98rem;
        font-weight:700;
        letter-spacing:-.01em;
    }

    .system-pill {
        display:inline-flex;
        align-items:center;
        gap:.45rem;
        border:1px solid var(--border);
        background:rgba(255,255,255,.015);
        border-radius:999px;
        padding:.48rem .75rem;
        font-size:.72rem;
        color:var(--muted);
    }

    .system-dot {
        width:7px;
        height:7px;
        border-radius:999px;
        background:var(--green);
        box-shadow:0 0 0 4px rgba(79,209,139,.08);
    }

    /* hero */
    .hero {
        text-align:center;
        padding: .2rem 0 3.2rem;
    }

    .eyebrow {
        font-family:'IBM Plex Mono',monospace;
        color:var(--accent);
        font-size:.69rem;
        font-weight:600;
        letter-spacing:.22em;
        text-transform:uppercase;
        margin-bottom:1.1rem;
    }

    .hero-title {
        font-size:clamp(4.6rem,9vw,7.4rem);
        line-height:.92;
        letter-spacing:-.075em;
        font-weight:800;
        color:var(--text);
        margin:0;
    }

    .hero-title span {
        color:var(--accent);
    }

    .hero-sub {
        max-width:650px;
        margin:2rem auto 0;
        color:var(--muted);
        font-size:1rem;
        line-height:1.65;
    }

    /* main grid */
    .section-label {
        font-family:'IBM Plex Mono',monospace;
        font-size:.67rem;
        letter-spacing:.14em;
        text-transform:uppercase;
        color:var(--muted-2);
        margin-bottom:.75rem;
        font-weight:600;
    }

    .workspace-card {
        border:1px solid var(--border);
        border-radius:18px;
        background:
            linear-gradient(180deg, rgba(255,255,255,.018), rgba(255,255,255,.008)),
            var(--surface);
        padding:1.45rem;
        box-shadow:0 16px 50px rgba(0,0,0,.12);
    }

    .flow-card {
        border:1px solid var(--border-soft);
        border-radius:14px;
        background:var(--surface-2);
        padding:1.2rem;
        margin-bottom:1.25rem;
    }

    .flow-row {
        display:flex;
        align-items:center;
        justify-content:center;
        gap:.55rem;
        flex-wrap:wrap;
    }

    .flow-token {
        font-family:'IBM Plex Mono',monospace;
        font-size:.63rem;
        letter-spacing:.08em;
        color:#c4c9d0;
        font-weight:600;
    }

    .flow-arrow {
        color:var(--accent);
        opacity:.75;
    }

    .flow-caption {
        font-family:'IBM Plex Mono',monospace;
        text-align:center;
        font-size:.6rem;
        letter-spacing:.12em;
        color:var(--muted-2);
        margin-top:.7rem;
    }

    .field-label {
        font-family:'IBM Plex Mono',monospace;
        color:var(--accent);
        font-size:.68rem;
        font-weight:600;
        letter-spacing:.11em;
        text-transform:uppercase;
        margin-bottom:.55rem;
    }

    .stTextInput input {
        background:#f5f6f8 !important;
        color:#23262d !important;
        border:1px solid #d7dbe1 !important;
        border-radius:10px !important;
        min-height:46px !important;
        font-size:.87rem !important;
        padding:0 .95rem !important;
        box-shadow:none !important;
    }

    .stTextInput input:focus {
        border-color:#ff9a54 !important;
        box-shadow:0 0 0 3px rgba(255,107,0,.10) !important;
    }

    .stTextInput input::placeholder {
        color:#8c929c !important;
    }

    div[data-testid="stFormSubmitButton"] button {
        width:100%;
        min-height:46px;
        border:none !important;
        border-radius:10px !important;
        background:linear-gradient(135deg,var(--accent-2),var(--accent)) !important;
        color:white !important;
        font-weight:700 !important;
        font-size:.87rem !important;
        box-shadow:0 10px 30px rgba(255,107,0,.16);
        margin-top:.7rem;
    }

    div[data-testid="stFormSubmitButton"] button:hover {
        transform:translateY(-1px);
        box-shadow:0 12px 34px rgba(255,107,0,.22);
    }

    .try-title {
        font-family:'IBM Plex Mono',monospace;
        font-size:.63rem;
        color:var(--muted-2);
        letter-spacing:.10em;
        text-transform:uppercase;
        margin:1.5rem 0 .55rem;
    }

    .stButton button {
        background:var(--surface-2) !important;
        color:#c9ced5 !important;
        border:1px solid var(--border) !important;
        border-radius:9px !important;
        min-height:40px;
        font-size:.78rem !important;
        font-weight:600 !important;
        box-shadow:none !important;
    }

    .stButton button:hover {
        border-color:#4a3a31 !important;
        color:#fff !important;
    }

    /* pipeline */
    .pipeline-heading {
        font-size:1.05rem;
        font-weight:700;
        letter-spacing:-.02em;
        margin:.2rem 0 1rem;
    }

    .p-card {
        display:flex;
        align-items:center;
        gap:1rem;
        border:1px solid var(--border);
        border-radius:13px;
        padding:1rem 1.05rem;
        background:var(--surface);
        margin-bottom:.75rem;
        transition:.2s ease;
    }

    .p-card:hover {
        border-color:#313844;
        background:var(--surface-2);
    }

    .p-num {
        font-family:'IBM Plex Mono',monospace;
        color:var(--accent);
        font-size:.72rem;
        font-weight:600;
        min-width:28px;
    }

    .p-body {
        flex:1;
    }

    .p-name {
        color:var(--text);
        font-size:.9rem;
        font-weight:700;
        margin-bottom:.18rem;
    }

    .p-desc {
        color:var(--muted-2);
        font-size:.72rem;
        line-height:1.4;
    }

    .p-badge {
        font-family:'IBM Plex Mono',monospace;
        font-size:.58rem;
        letter-spacing:.10em;
        color:var(--muted-2);
        border:1px solid var(--border-soft);
        border-radius:999px;
        padding:.35rem .5rem;
    }

    /* results */
    .result-head {
        display:flex;
        align-items:flex-end;
        justify-content:space-between;
        gap:1rem;
        margin:3.4rem 0 1.1rem;
        padding-top:2.2rem;
        border-top:1px solid var(--border-soft);
    }

    .result-title {
        font-size:1.2rem;
        font-weight:700;
        letter-spacing:-.02em;
    }

    .result-meta {
        color:var(--muted-2);
        font-size:.73rem;
        margin-top:.25rem;
    }

    .score-card {
        min-width:110px;
        text-align:right;
    }

    .score-label {
        font-family:'IBM Plex Mono',monospace;
        font-size:.58rem;
        letter-spacing:.12em;
        color:var(--muted-2);
        text-transform:uppercase;
    }

    .score-value {
        color:var(--accent);
        font-size:1.55rem;
        font-weight:800;
        margin-top:.2rem;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap:.25rem;
        border-bottom:1px solid var(--border);
    }

    .stTabs [data-baseweb="tab"] {
        font-family:'Inter',sans-serif;
        color:var(--muted);
        font-size:.8rem;
        font-weight:600;
        padding:.65rem .8rem;
    }

    .stTabs [aria-selected="true"] {
        color:var(--text) !important;
        border-bottom:2px solid var(--accent) !important;
    }

    .report-card {
        background:var(--surface);
        border:1px solid var(--border);
        border-radius:14px;
        padding:1.5rem;
        margin-top:1rem;
    }

    .stDownloadButton button {
        margin-top:.8rem;
        background:transparent !important;
        color:var(--accent) !important;
        border:1px solid rgba(255,107,0,.38) !important;
        border-radius:9px !important;
        font-size:.76rem !important;
        min-height:38px;
    }

    .stDownloadButton button:hover {
        border-color:var(--accent) !important;
        background:var(--accent-soft) !important;
    }

    details {
        background:var(--surface) !important;
        border:1px solid var(--border) !important;
        border-radius:12px !important;
    }

    details summary {
        color:#c5cad1 !important;
        font-size:.78rem !important;
        font-weight:600 !important;
    }

    .footer-note {
        text-align:center;
        color:#4f5661;
        font-family:'IBM Plex Mono',monospace;
        font-size:.58rem;
        letter-spacing:.11em;
        margin-top:4rem;
        padding-top:1.6rem;
        border-top:1px solid var(--border-soft);
    }

    .stAlert {
        background:var(--surface) !important;
        border:1px solid var(--border) !important;
        color:var(--text) !important;
    }

    @media (max-width:900px) {
        .main .block-container,
        .block-container {
            padding-left:1rem;
            padding-right:1rem;
        }

        .topbar {
            margin-bottom:2.4rem;
        }

        .hero {
            padding-bottom:2rem;
        }

        .hero-title {
            font-size:clamp(3.8rem,18vw,5.4rem);
        }

        .hero-sub {
            max-width:92%;
            font-size:.9rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Header
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="topbar">
        <div class="brand">
            <div class="brand-mark">R</div>
            <div class="brand-name">Researchy</div>
        </div>
        <div class="system-pill">
            <span class="system-dot"></span>
            Research workspace
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Hero
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">MULTI-AGENT RESEARCH WORKSPACE</div>
        <h1 class="hero-title">Research<span>y</span></h1>
        <div class="hero-sub">
            Search the web, inspect evidence, draft a structured report and run an independent
            critique — in one focused research workflow.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Main workspace
# -----------------------------------------------------------------------------
left, right = st.columns([5, 6], gap="large")

with left:
    st.markdown('<div class="section-label">Research input</div>', unsafe_allow_html=True)
    st.markdown('<div class="workspace-card">', unsafe_allow_html=True)

    st.markdown(
        """
        <div class="flow-card">
            <div class="flow-row">
                <span class="flow-token">SEARCH</span>
                <span class="flow-arrow">→</span>
                <span class="flow-token">READ</span>
                <span class="flow-arrow">→</span>
                <span class="flow-token">WRITE</span>
                <span class="flow-arrow">→</span>
                <span class="flow-token">CRITIQUE</span>
            </div>
            <div class="flow-caption">4 STAGES · 1 REVIEWED REPORT</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="field-label">Research topic</div>', unsafe_allow_html=True)

    with st.form("research_form", clear_on_submit=False):
        topic = st.text_input(
            "Research topic",
            key="topic_input",
            placeholder="e.g. How is generative AI changing software engineering jobs?",
            label_visibility="collapsed",
        )
        submitted = st.form_submit_button("Run Research")

    st.markdown('<div class="try-title">Suggested topics</div>', unsafe_allow_html=True)

    suggestions = [
        "LLM agents in 2026",
        "AI and software engineering jobs",
        "CRISPR gene editing",
    ]

    for s in suggestions:
        if st.button(s, key=f"suggestion_{s}", use_container_width=True):
            st.session_state.pending_topic = s
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


with right:
    st.markdown('<div class="section-label">Pipeline</div>', unsafe_allow_html=True)
    st.markdown('<div class="workspace-card">', unsafe_allow_html=True)
    st.markdown('<div class="pipeline-heading">Research pipeline</div>', unsafe_allow_html=True)

    for _, num, name, desc in STAGES:
        st.markdown(
            f"""
            <div class="p-card">
                <div class="p-num">{num}</div>
                <div class="p-body">
                    <div class="p-name">{name}</div>
                    <div class="p-desc">{desc}</div>
                </div>
                <div class="p-badge">READY</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("</div>", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# Run pipeline
# -----------------------------------------------------------------------------
if submitted:
    if not topic.strip():
        st.warning("Enter a research topic first.")
    elif not os.getenv("MISTRAL_API_KEY") or not os.getenv("TAVILY_API_KEY"):
        st.error("MISTRAL_API_KEY and TAVILY_API_KEY are required in your .env file.")
    else:
        try:
            with st.status("Running research workflow", expanded=True) as status:
                st.write("Searching for relevant sources")
                st.write("Reading and extracting evidence")
                st.write("Drafting the research report")
                st.write("Running the critic review")

                result = run_research_pipeline(topic.strip())

                status.update(
                    label="Research completed",
                    state="complete",
                    expanded=False,
                )

            record = {
                "topic": topic.strip(),
                "report": result["report"],
                "critic_report": result["critic_report"],
                "search_result": result["search_result"],
                "scraped_content": result["scraped_content"],
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }

            st.session_state.result = record
            st.session_state.history.append(record)

        except Exception as exc:
            st.error("The research workflow could not complete.")
            st.exception(exc)


# -----------------------------------------------------------------------------
# Results
# -----------------------------------------------------------------------------
result = st.session_state.result

if result:
    score = extract_score(result.get("critic_report", ""))

    st.markdown(
        f"""
        <div class="result-head">
            <div>
                <div class="result-title">{result["topic"]}</div>
                <div class="result-meta">Generated {result["timestamp"]}</div>
            </div>
            <div class="score-card">
                <div class="score-label">Critic score</div>
                <div class="score-value">{score + "/10" if score else "Reviewed"}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_report, tab_critique, tab_evidence = st.tabs(
        ["Report", "Critic review", "Research evidence"]
    )

    with tab_report:
        st.markdown('<div class="report-card">', unsafe_allow_html=True)
        st.markdown(result["report"])
        st.markdown("</div>", unsafe_allow_html=True)

        safe_name = re.sub(r"[^A-Za-z0-9_-]+", "_", result["topic"][:42]).strip("_")
        st.download_button(
            "Download report",
            data=result["report"],
            file_name=f"{safe_name or 'researchy'}_report.md",
            mime="text/markdown",
        )

    with tab_critique:
        st.markdown('<div class="report-card">', unsafe_allow_html=True)
        st.markdown(result["critic_report"])
        st.markdown("</div>", unsafe_allow_html=True)

    with tab_evidence:
        with st.expander("Search agent output", expanded=True):
            st.markdown(result["search_result"])

        with st.expander("Reader agent output", expanded=False):
            st.markdown(result["scraped_content"])


# -----------------------------------------------------------------------------
# History
# -----------------------------------------------------------------------------
if st.session_state.history:
    with st.expander(f"Recent research runs · {len(st.session_state.history)}"):
        for i, item in enumerate(reversed(st.session_state.history[-6:])):
            label = f"{item['topic'][:60]} · {item['timestamp']}"
            if st.button(label, key=f"history_{i}", use_container_width=True):
                st.session_state.result = item
                st.rerun()


st.markdown(
    """
    <div class="footer-note">
        RESEARCHY · LANGCHAIN · MISTRAL · TAVILY · STREAMLIT
    </div>
    """,
    unsafe_allow_html=True,
)
