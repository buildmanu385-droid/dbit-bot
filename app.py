import json
import  os
import streamlit as st

if "auth" not in st.session_state:
    st.session_state.auth = False

if not st.session_state.auth:
    st.title("🔒 DBIT Chatbot")
    pw = st.text_input("Enter password", type="password")
    if st.button("Login"):
        if pw == "dbit2026":
            st.session_state.auth = True
            st.rerun()
        else:
            st.error("Wrong password")
    st.stop()
st.markdown("""
<style>
/* Clear, readable answer text */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] span,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #111111 !important;
    font-size: 17px !important;
    line-height: 1.75 !important;
    letter-spacing: 0.2px !important;
}
@keyframes shine {
    0%   { text-shadow: 0 0 5px #ffd700, 0 0 10px #ffd700; transform: scale(1); }
    50%  { text-shadow: 0 0 22px #ffd700, 0 0 45px #ff8c00; transform: scale(1.25); }
    100% { text-shadow: 0 0 5px #ffd700, 0 0 10px #ffd700; transform: scale(1); }
}
.shiny-star {
    display: inline-block;
    animation: shine 1.5s infinite;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
div.stButton > button {
    background: linear-gradient(90deg, #ff512f, #dd2476);
    color: white;
    font-size: 22px;
    font-weight: bold;
    padding: 14px 45px;
    border: none;
    border-radius: 14px;
    box-shadow: 0 0 15px #dd2476;
    transition: all 0.3s ease;
}
div.stButton > button:hover {
    box-shadow: 0 0 28px #ff512f;
    transform: scale(1.06);
}
</style>
""", unsafe_allow_html=True)
logo_path = os.path.join(os.path.dirname(__file__), "dbit_logo.png")
if os.path.exists(logo_path):
    left, mid, right = st.columns([1, 2, 1])
    with mid:
        st.image(logo_path, width=500)
    

st.markdown(
  st.markdown(
    "<h1 style='text-align:center; font-family:Poppins, Montserrat, sans-serif; "
    "font-size:42px; font-weight:800; letter-spacing:2px; color:#111111; "
    "text-shadow:0 0 10px rgba(0,0,0,0.25);'>"
    "Welcome to the DBIT Chatbot</h1>"
    "<div style='text-align:center; margin-top:-4px;'>"
    "<span style='display:inline-block; width:200px; height:4px; "
    "background:linear-gradient(90deg,#0b3d91,#00c6ff,#0b3d91); "
    "border-radius:4px;'></span></div>",
    unsafe_allow_html=True,
)
)

import re
import difflib
import streamlit as st

st.set_page_config(
    page_title="DBIT Campus Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

KB_PATH = os.path.join(os.path.dirname(__file__), "dbit_kb.json")
with open(KB_PATH, "r", encoding="utf-8") as f:
    KNOWLEDGE = json.load(f)

STOPWORDS = {
    "the", "is", "a", "an", "of", "to", "in", "for", "on", "at", "and", "or",
    "what", "how", "where", "when", "why", "who", "which", "does", "do", "can",
    "i", "my", "me", "we", "you", "your", "it", "this", "that", "are", "was",
    "be", "with", "about", "tell", "give", "please", "dbit", "college"
}


def tokens(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {w for w in words if w not in STOPWORDS and len(w) > 1}


def find_answer(query):
    q_tokens = tokens(query)
    if not q_tokens:
        return None, 0.0

    best_entry = None
    best_score = 0.0

    for entry in KNOWLEDGE:
        keyword_tokens = set()
        for kw in entry["keywords"]:
            keyword_tokens |= tokens(kw)
        keyword_overlap = len(q_tokens & keyword_tokens) / max(len(q_tokens), 1)

        question_similarity = difflib.SequenceMatcher(
            None, query.lower(), entry["question"].lower()
        ).ratio()

        score = (0.7 * keyword_overlap) + (0.3 * question_similarity)

        if score > best_score:
            best_score = score
            best_entry = entry

    if best_entry and best_score >= 0.18:
        return best_entry, best_score
    return None, best_score


def generate_response(query):
    entry, score = find_answer(query)
    if entry:
        return entry["answer"], entry["source"], round(score * 100)
    return (
        "I could not find this information in the official DBIT website content "
        "available to me. Please check the official website or contact the college "
        "at +91-8880-716-716 / admissions@dbit.co.in for confirmed details.",
        "Not found in the current knowledge base",
        0,
    )


st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #f7f9fc 0%, #eef4ff 50%, #fdf7ee 100%);
    }

    .welcome-wrap {
        max-width: 980px;
        margin: 0 auto;
        padding: 40px 20px 20px 20px;
        text-align: center;
    }

    .badge {
        display: inline-block;
        background: #e8f0ff;
        color: #1d4ed8;
        padding: 7px 16px;
        border-radius: 999px;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 0.3px;
        margin-bottom: 22px;
    }

    .hero-title {
        font-size: 52px;
        line-height: 1.08;
        font-weight: 800;
        color: #0f172a;
        margin: 0 0 18px 0;
        letter-spacing: -1.5px;
    }

    .hero-title span {
        background: linear-gradient(90deg, #1d4ed8, #7c3aed);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .hero-sub {
        font-size: 18px;
        color: #475569;
        max-width: 720px;
        margin: 0 auto 28px auto;
        line-height: 1.7;
    }

    .info-card {
        background: rgba(255,255,255,0.82);
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 24px;
        text-align: left;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
        height: 100%;
    }

    .info-card h4 {
        margin: 0 0 10px 0;
        color: #0f172a;
        font-size: 17px;
    }

    .info-card p {
        margin: 0;
        color: #64748b;
        font-size: 14px;
        line-height: 1.6;
    }

    .example-pill {
        display: inline-block;
        background: #ffffff;
        border: 1px solid #dbe4f0;
        color: #334155;
        border-radius: 999px;
        padding: 10px 16px;
        margin: 6px 6px 0 0;
        font-size: 13.5px;
        font-weight: 500;
    }

    .chat-header {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 20px 24px;
        margin-bottom: 18px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.05);
    }

    .chat-header h2 {
        margin: 0;
        color: #0f172a;
        font-size: 24px;
    }

    .chat-header p {
        margin: 6px 0 0 0;
        color: #64748b;
        font-size: 14px;
    }

    .source-box {
        background: #f8fafc;
        border-left: 3px solid #2563eb;
        border-radius: 8px;
        padding: 9px 13px;
        margin-top: 9px;
        color: #475569;
        font-size: 12.5px;
    }

    .footer-note {
        text-align: center;
        color: #94a3b8;
        font-size: 12px;
        margin-top: 24px;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
        border: 1px solid #dbe4f0;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        border-color: #2563eb;
        color: #1d4ed8;
    }

    [data-testid="stChatInput"] textarea {
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "messages" not in st.session_state:
    st.session_state.messages = []


def go_to_chat():
    st.session_state.page = "chat"


if st.session_state.page == "welcome":
    st.markdown("""
    <div class="welcome-wrap">
        <div class="badge">🎓 DBIT CAMPUS ASSISTANT</div>
        <h1 class="hero-title">Your college questions,<br><span>answered instantly.</span></h1>
        <p class="hero-sub">
            A student-friendly assistant built from the official Don Bosco Institute of Technology
            website. Ask about courses, admissions, placements, hostel, campus facilities, and more.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        if st.button("Start Chat  →", use_container_width=True, type="primary"):
            go_to_chat()
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div class="info-card">
            <h4>📚 Official Information</h4>
            <p>Answers are based on content published on the DBIT official website.</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="info-card">
            <h4>⚡ Instant Answers</h4>
            <p>Get quick responses about admissions, courses, fees guidance, and campus life.</p>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="info-card">
            <h4>🔗 Source Included</h4>
            <p>Every answer shows the website section it came from, so you can verify it.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center; color:#64748b; font-weight:700; margin-bottom:20px;'>Try asking</div>", unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align:center;'>
        <span class="example-pill">What courses are offered?</span>
        <span class="example-pill">How are placements?</span>
        <span class="example-pill">Is DBIT autonomous?</span>
        <span class="example-pill">What documents are required?</span>
        <span class="example-pill">Does DBIT have a hostel?</span>
        <span class="example-pill">How can I contact the college?</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer-note">
        Demo project for academic purposes. For official confirmation, always refer to www.dbit.edu.in.
    </div>
    """, unsafe_allow_html=True)

else:
    top_left, top_right = st.columns([5, 1])
    with top_left:
        st.markdown("""
        <div class="chat-header">
            <h2>🎓 DBIT Campus Assistant</h2>
            <p>Ask me anything about Don Bosco Institute of Technology, Bengaluru.</p>
        </div>
        """, unsafe_allow_html=True)
    with top_right:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("← Home", use_container_width=True):
            st.session_state.page = "welcome"
            st.rerun()

    with st.sidebar:
        st.markdown("### Quick Questions")
        quick_questions = [
            "What courses are offered?",
            "How are placements at DBIT?",
            "Is DBIT autonomous?",
            "What is the contact number?",
            "What documents are required for admission?",
            "Does DBIT have a hostel?",
            "What facilities are on campus?",
            "What are the CET and COMED-K codes?",
        ]
        for question in quick_questions:
            if st.button(question, use_container_width=True):
                st.session_state.pending_question = question

        st.divider()
        if st.button("Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

        st.divider()
        st.caption("Answers are based on the official DBIT website content. For confirmation, visit www.dbit.edu.in.")

    if not st.session_state.messages:
        st.info("👋 Welcome! Ask a question below, or choose one from the sidebar to get started.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("source"):
                st.markdown(
                    f"<div class='source-box'>📌 <b>Source:</b> {message['source']}</div>",
                    unsafe_allow_html=True,
                )

    user_input = st.chat_input("Ask about courses, admissions, placements, hostel...")

    if "pending_question" in st.session_state and st.session_state.pending_question:
        user_input = st.session_state.pending_question
        st.session_state.pending_question = None

    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        answer, source, confidence = generate_response(user_input)

        with st.chat_message("assistant"):
            st.markdown(answer)
            st.markdown(
                f"<div class='source-box'>📌 <b>Source:</b> {source}</div>",
                unsafe_allow_html=True,
            )
            st.caption("✨ DBIT Bot — here to help you anytime ✨")
